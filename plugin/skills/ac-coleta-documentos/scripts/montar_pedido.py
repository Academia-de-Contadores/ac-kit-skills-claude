#!/usr/bin/env python3
"""Monta o pedido único de documentos ao cliente a partir das fichas dos POPs.

Lê as `entradas` da ficha de cada POP que roda para o cliente no mês, pega as
de origem `cliente` (e as de origem "a definir", marcadas para conferir), junta
documentos iguais de POPs diferentes, põe os obrigatórios primeiro, diz para
que POP cada documento serve e escreve a mensagem pronta (WhatsApp e e-mail).

Mandar a mensagem é ato externo: o script NUNCA envia. Quem envia é a
contadora, ou a IA pelo conector que ela liberou, depois do ok gravado em
`aprovar`. O ok guarda o hash do pedido; se o pedido ou a mensagem mudar
depois, `marcar-enviado` recusa.

Uso:
  montar --cliente cliente.json --competencia AAAA-MM (--pops FIS-63,DP-11 | --lista pops.json)
         [--skills <pasta com as skills>] [--prazo AAAA-MM-DD] [--assinatura "Nome"]
         [--sem-a-definir] --saida pedido.json [--md pedido.md]
  montar --lead "Nome do lead" [--canal whatsapp] ...   (no lugar de --cliente, POP SOC-21)
  aprovar        --pedido pedido.json --por "Nome da contadora" --texto "pode mandar"
  marcar-enviado --pedido pedido.json --canal whatsapp|email [--quando AAAA-MM-DDTHH:MM] [--via contadora|conector]
  modelo         --saida pops.modelo.json    (exemplo de lista de POPs)

A lista de POPs (--lista) aceita uma lista de textos ["FIS-63"], uma lista de
objetos com a chave `codigo` ou `pop`, ou um objeto com a lista em `pops`.
Só biblioteca padrão (PyYAML é opcional, via ler_yaml).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import unicodedata
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pacote_entrega import ler_pop  # noqa: E402
from cliente import validar_cliente  # noqa: E402

VERSAO = 1
CANAIS = ("whatsapp", "email")
MESES = ("janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho",
         "agosto", "setembro", "outubro", "novembro", "dezembro")
ARTIGOS = {"o", "a", "os", "as", "um", "uma", "uns", "umas", "de", "da", "do", "das", "dos"}
GATE = "a contadora aprova antes de qualquer envio ao cliente (aprovar grava o hash do que foi aprovado)"


class ErroPedido(Exception):
    pass


# ---------------------------------------------------------------------------
# Texto
# ---------------------------------------------------------------------------

def sem_acento(texto: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", str(texto)) if unicodedata.category(c) != "Mn")


def chave_documento(nome: str) -> str:
    """Nome normalizado para juntar documentos iguais: minúsculas, sem acento,
    sem o que está entre parênteses, sem artigos e preposições curtas."""
    t = re.sub(r"\([^)]*\)", " ", str(nome))
    t = sem_acento(t).lower()
    palavras = re.findall(r"[a-z0-9]+", t)
    return " ".join(p for p in palavras if p not in ARTIGOS)


def competencia_extenso(competencia: str) -> str:
    m = re.fullmatch(r"(\d{4})-(\d{2})", competencia or "")
    if not m or not 1 <= int(m.group(2)) <= 12:
        raise ErroPedido("competência precisa ser AAAA-MM (ex.: 2026-11)")
    return f"{MESES[int(m.group(2)) - 1]}/{m.group(1)}"


def data_br(iso: str) -> str:
    try:
        return datetime.strptime(iso, "%Y-%m-%d").strftime("%d/%m/%Y")
    except ValueError:
        raise ErroPedido("prazo precisa ser AAAA-MM-DD") from None


def _maiuscula(texto: str) -> str:
    return texto[:1].upper() + texto[1:]


def agora(em: str | None = None) -> str:
    return em or datetime.now().astimezone().isoformat(timespec="seconds")


# ---------------------------------------------------------------------------
# Lista de POPs e fichas
# ---------------------------------------------------------------------------

def ler_lista(caminho: Path) -> list[str]:
    try:
        bruto = json.loads(Path(caminho).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise ErroPedido(f"não consegui ler a lista de POPs {caminho}: {e}") from None
    if isinstance(bruto, dict):
        for k in ("pops", "lista", "itens", "calendario"):
            if isinstance(bruto.get(k), list):
                bruto = bruto[k]
                break
        else:
            raise ErroPedido("a lista de POPs precisa ser uma lista (ou um objeto com a lista em `pops`)")
    if not isinstance(bruto, list):
        raise ErroPedido("a lista de POPs precisa ser uma lista")
    codigos = []
    for item in bruto:
        if isinstance(item, dict):
            item = item.get("codigo") or item.get("pop")
        if isinstance(item, str) and item.strip():
            codigos.append(item.strip().upper())
    return codigos


def juntar_codigos(texto: str | None, lista: Path | None) -> list[str]:
    codigos = [c.strip().upper() for c in (texto or "").split(",") if c.strip()]
    if lista:
        codigos += ler_lista(lista)
    vistos: list[str] = []
    for c in codigos:
        if c not in vistos:
            vistos.append(c)
    if not vistos:
        raise ErroPedido("nenhum POP indicado (use --pops FIS-63,DP-11 ou --lista pops.json)")
    return vistos


def pasta_skills_padrao() -> Path:
    return Path(__file__).resolve().parents[2]


def achar_ficha(codigo: str, skills: Path) -> Path | None:
    for cand in sorted(skills.glob(f"*/pops/{codigo}.md")) + [skills / "pops" / f"{codigo}.md"]:
        if cand.is_file():
            return cand
    return None


def _origem(valor) -> str:
    return sem_acento(str(valor or "")).lower().strip()


def tipo_origem(valor) -> str | None:
    """'cliente', 'a_definir' ou None (o documento não vem do cliente)."""
    o = _origem(valor)
    if o.startswith("cliente"):
        return "cliente"
    if o in ("a definir", "", "none", "null"):
        return "a_definir"
    return None


def juntar_documentos(codigos: list[str], skills: Path) -> tuple[list[dict], list[str], dict]:
    docs: dict[str, dict] = {}
    avisos: list[str] = []
    titulos: dict[str, str] = {}
    for cod in codigos:
        arq = achar_ficha(cod, skills)
        if arq is None:
            avisos.append(f"{cod}: POP não encontrado na pasta de skills; nada foi pedido para ele")
            continue
        pop = ler_pop(arq)
        titulos[cod] = str(pop.get("titulo") or cod)
        entradas = (pop.get("ficha") or {}).get("entradas") or []
        if not entradas:
            avisos.append(f"{cod}: a ficha não tem entradas; nada foi pedido para ele")
            continue
        achou = False
        for e in entradas:
            if not isinstance(e, dict) or not e.get("documento"):
                continue
            tipo = tipo_origem(e.get("origem"))
            if tipo is None:
                continue
            achou = True
            nome = str(e["documento"]).strip()
            chave = chave_documento(nome)
            if not chave:
                continue
            d = docs.get(chave)
            if d is None:
                d = docs[chave] = {"nome": _maiuscula(nome), "chave": chave, "obrigatorio": False,
                                   "confirmar_origem": True, "formato": None, "servem": [], "ordem": len(docs)}
            if tipo == "cliente":
                d["confirmar_origem"] = False
            if e.get("obrigatorio") is True:
                d["obrigatorio"] = True
            fmt = str(e.get("formato") or "").strip()
            if fmt and fmt.lower() != "a definir" and not d["formato"]:
                d["formato"] = fmt
            if all(s["pop"] != cod for s in d["servem"]):
                d["servem"].append({"pop": cod, "titulo": titulos[cod]})
        if not achou:
            avisos.append(f"{cod}: nenhuma entrada vem do cliente (origem escritório, sistema ou contadora)")
    ordenados = sorted(docs.values(), key=lambda d: (not d["obrigatorio"], d["confirmar_origem"], d["ordem"]))
    for n, d in enumerate(ordenados, 1):
        d["id"] = f"D{n}"
        d["no_pedido"] = True
        d.pop("ordem")
    return ordenados, avisos, titulos


# ---------------------------------------------------------------------------
# Mensagem
# ---------------------------------------------------------------------------

def _linhas_lista(docs: list[dict]) -> list[str]:
    linhas = []
    for n, d in enumerate([x for x in docs if x["no_pedido"]], 1):
        extra = "" if d["obrigatorio"] else " (se tiver)"
        linhas.append(f"{n}. {d['nome']}{extra}")
    return linhas


def montar_mensagens(cliente: dict, competencia: str, prazo: str | None, docs: list[dict],
                     assinatura: str | None) -> dict:
    contato = (cliente.get("contato") or {}).get("nome") or ""
    empresa = cliente.get("nome_fantasia") or cliente.get("razao_social") or ""
    mes = competencia_extenso(competencia)
    quando = f"até {data_br(prazo)}" if prazo else "o quanto antes"
    lista = "\n".join(_linhas_lista(docs))
    assina = assinatura or "Escritório"
    ola = f"Olá, {contato}!" if contato else "Olá!"
    whats = (f"{ola} Para fechar {mes} da {empresa}, preciso destes documentos {quando}:\n"
             f"{lista}\n"
             "Pode mandar por aqui mesmo, em PDF ou foto bem nítida. "
             "Se algo não existir neste mês, me avise. Obrigada!\n"
             f"{assina}")
    email = {
        "assunto": f"Documentos de {mes} - {empresa}",
        "corpo": (f"{ola}\n\n"
                  f"Para fechar {mes} da {empresa}, precisamos dos documentos abaixo {quando}:\n\n"
                  f"{lista}\n\n"
                  "Responda este e-mail com os arquivos em anexo (PDF ou foto nítida). "
                  "Se algum item não existir neste mês, nos avise.\n\n"
                  f"Atenciosamente,\n{assina}"),
    }
    return {"whatsapp": whats, "email": email}


# ---------------------------------------------------------------------------
# Hash e aprovação (também usados pela cobrança de conferir_recebidos.py)
# ---------------------------------------------------------------------------

def conteudo_aprovavel(doc: dict) -> dict:
    return {
        "tipo": doc.get("tipo"),
        "cliente": (doc.get("cliente") or {}).get("id"),
        "competencia": doc.get("competencia"),
        "prazo": doc.get("prazo"),
        "documentos": [{"id": d.get("id"), "nome": d.get("nome"), "obrigatorio": d.get("obrigatorio"),
                        "no_pedido": d.get("no_pedido")} for d in doc.get("documentos", [])],
        "mensagens": doc.get("mensagens"),
    }


def hash_conteudo(doc: dict) -> str:
    bruto = json.dumps(conteudo_aprovavel(doc), ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(bruto.encode("utf-8")).hexdigest()


def aprovar(doc: dict, por: str, texto: str, em: str | None = None) -> dict:
    if not (por or "").strip() or not (texto or "").strip():
        raise ErroPedido("aprovação precisa de quem aprovou (--por) e do texto dela (--texto)")
    if not any(d.get("no_pedido") for d in doc.get("documentos", [])):
        raise ErroPedido("não há nada a aprovar: o pedido não tem documentos")
    registro = {"por": por.strip(), "texto": texto.strip(), "em": agora(em), "hash": hash_conteudo(doc)}
    doc["aprovacao"] = registro
    doc.setdefault("aprovacoes", []).append(registro)
    return registro


def aprovacao_valida(doc: dict) -> tuple[bool, str]:
    ap = doc.get("aprovacao")
    if not ap:
        return False, "sem aprovação da contadora (rode `aprovar` primeiro)"
    if ap.get("hash") != hash_conteudo(doc):
        return False, "o conteúdo mudou depois do ok da contadora (documentos, prazo ou mensagem); aprove de novo"
    return True, "ok"


def marcar_enviado(doc: dict, canal: str, quando: str | None = None, via: str = "contadora") -> dict:
    if canal not in CANAIS:
        raise ErroPedido(f"canal precisa ser um de: {', '.join(CANAIS)}")
    if via not in ("contadora", "conector"):
        raise ErroPedido("--via precisa ser contadora ou conector")
    valida, motivo = aprovacao_valida(doc)
    if not valida:
        raise ErroPedido(f"não marquei como enviado: {motivo}")
    registro = {"canal": canal, "quando": agora(quando), "via": via, "hash": doc["aprovacao"]["hash"]}
    doc.setdefault("envios", []).append(registro)
    return registro


# ---------------------------------------------------------------------------
# Montagem
# ---------------------------------------------------------------------------

def carregar_cliente(caminho: Path | None, lead: str | None, canal: str | None) -> tuple[dict, list[str]]:
    avisos: list[str] = []
    if lead:
        cliente = {"id": re.sub(r"[^a-z0-9]+", "-", sem_acento(lead).lower()).strip("-") or "lead",
                   "razao_social": lead, "contato": {"nome": lead, "canal": canal or "whatsapp"}, "lead": True}
        return cliente, avisos
    if not caminho:
        raise ErroPedido("falta --cliente cliente.json (ou --lead no atendimento de um lead, POP SOC-21)")
    try:
        cliente = json.loads(Path(caminho).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise ErroPedido(f"não consegui ler o cliente {caminho}: {e}") from None
    erros = validar_cliente(cliente)
    if erros:
        raise ErroPedido("cliente.json inválido: " + "; ".join(erros))
    contato = cliente.get("contato") or {}
    if not contato.get("nome"):
        avisos.append("cliente.json sem contato.nome: a mensagem sai sem o nome de quem recebe")
    if contato.get("canal") not in CANAIS:
        avisos.append("cliente.json sem contato.canal (whatsapp ou email): pergunte à contadora por onde pedir")
    return cliente, avisos


def montar(cliente: dict, competencia: str, codigos: list[str], skills: Path, prazo: str | None = None,
           assinatura: str | None = None, sem_a_definir: bool = False, avisos_cliente=None) -> dict:
    competencia_extenso(competencia)
    if prazo:
        data_br(prazo)
    docs, avisos, titulos = juntar_documentos(codigos, skills)
    avisos = list(avisos_cliente or []) + avisos
    a_conferir = [d for d in docs if d["confirmar_origem"]]
    if a_conferir:
        avisos.append(f"{len(a_conferir)} documento(s) com origem 'a definir' na ficha: conferir se é do cliente "
                      "antes de aprovar (use --sem-a-definir para deixá-los fora da mensagem)")
        if sem_a_definir:
            for d in a_conferir:
                d["no_pedido"] = False
    if not prazo:
        avisos.append("sem prazo: a mensagem diz 'o quanto antes'; combine a data com a contadora")
    if not any(d["no_pedido"] for d in docs):
        avisos.append("nenhum documento a pedir ao cliente")
    pedido = {
        "versao": VERSAO,
        "tipo": "pedido",
        "cliente": {k: cliente.get(k) for k in ("id", "razao_social", "nome_fantasia", "contato", "lead")
                    if cliente.get(k) is not None},
        "competencia": competencia,
        "prazo": prazo,
        "pops": [{"codigo": c, "titulo": titulos.get(c)} for c in codigos],
        "documentos": docs,
        "avisos": avisos,
        "gate": GATE,
        "mensagens": None,
        "aprovacao": None,
        "aprovacoes": [],
        "envios": [],
    }
    pedido["mensagens"] = montar_mensagens(cliente, competencia, prazo, docs, assinatura)
    pedido["hash_conteudo"] = hash_conteudo(pedido)
    return pedido


def pedido_em_md(pedido: dict) -> str:
    c = pedido["cliente"]
    linhas = [f"# Pedido de documentos: {c.get('razao_social')} · {competencia_extenso(pedido['competencia'])}", ""]
    linhas.append(f"Prazo: {data_br(pedido['prazo']) if pedido.get('prazo') else 'não definido'}")
    linhas.append(f"POPs: {', '.join(p['codigo'] for p in pedido['pops'])}")
    ap = pedido.get("aprovacao")
    linhas.append("Aprovação: " + (f"{ap['por']} em {ap['em']}" if ap else "AINDA SEM OK DA CONTADORA (nada foi enviado)"))
    if pedido.get("avisos"):
        linhas += ["", "## Avisos", ""] + [f"- {a}" for a in pedido["avisos"]]
    linhas += ["", "## Documentos", "",
               "| Nº | Documento | Obrigatório | Serve para | Observação |", "|---|---|---|---|---|"]
    n = 0
    for d in pedido["documentos"]:
        serve = "; ".join(f"{s['pop']}" for s in d["servem"])
        obs = "conferir se é do cliente" if d["confirmar_origem"] else ""
        if not d["no_pedido"]:
            num, obs = "-", (obs + "; fora da mensagem").strip("; ")
        else:
            n += 1
            num = str(n)
        linhas.append(f"| {num} | {d['nome']} | {'sim' if d['obrigatorio'] else 'não'} | {serve} | {obs} |")
    m = pedido["mensagens"]
    linhas += ["", "## Mensagem para WhatsApp", "", "```", m["whatsapp"], "```", "",
               "## Mensagem para e-mail", "", f"Assunto: {m['email']['assunto']}", "", "```", m["email"]["corpo"], "```"]
    if pedido.get("envios"):
        linhas += ["", "## Envios", ""] + [f"- {e['canal']} em {e['quando']} ({e['via']})" for e in pedido["envios"]]
    return "\n".join(linhas) + "\n"


# ---------------------------------------------------------------------------
# Linha de comando
# ---------------------------------------------------------------------------

def _ler_json(caminho: Path) -> dict:
    try:
        return json.loads(Path(caminho).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise ErroPedido(f"não consegui ler {caminho}: {e}") from None


def _gravar(caminho: Path, dados: dict) -> None:
    Path(caminho).write_text(json.dumps(dados, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Pedido único de documentos ao cliente")
    sub = ap.add_subparsers(dest="comando", required=True)

    p = sub.add_parser("montar", help="monta pedido.json e a mensagem pronta")
    p.add_argument("--cliente", type=Path)
    p.add_argument("--lead", help="nome do lead (atendimento SOC-21, sem cliente.json)")
    p.add_argument("--canal", choices=CANAIS, help="canal do lead (com --lead)")
    p.add_argument("--competencia", required=True, help="AAAA-MM")
    p.add_argument("--pops", help="códigos separados por vírgula")
    p.add_argument("--lista", type=Path, help="JSON com a lista de POPs do mês")
    p.add_argument("--skills", type=Path, help="pasta com as skills (padrão: a pasta acima desta skill)")
    p.add_argument("--prazo", help="AAAA-MM-DD")
    p.add_argument("--assinatura")
    p.add_argument("--sem-a-definir", action="store_true", help="deixa fora da mensagem as entradas com origem 'a definir'")
    p.add_argument("--saida", required=True, type=Path)
    p.add_argument("--md", type=Path)

    p = sub.add_parser("aprovar", help="grava o ok da contadora com o hash do pedido")
    p.add_argument("--pedido", required=True, type=Path)
    p.add_argument("--por", required=True)
    p.add_argument("--texto", required=True)
    p.add_argument("--em")

    p = sub.add_parser("marcar-enviado", help="registra o envio (só com aprovação válida)")
    p.add_argument("--pedido", required=True, type=Path)
    p.add_argument("--canal", required=True, choices=CANAIS)
    p.add_argument("--quando")
    p.add_argument("--via", default="contadora", choices=("contadora", "conector"))

    p = sub.add_parser("modelo", help="grava um exemplo de lista de POPs")
    p.add_argument("--saida", required=True, type=Path)

    args = ap.parse_args(argv)
    try:
        if args.comando == "montar":
            codigos = juntar_codigos(args.pops, args.lista)
            cliente, av = carregar_cliente(args.cliente, args.lead, args.canal)
            skills = args.skills or pasta_skills_padrao()
            pedido = montar(cliente, args.competencia, codigos, skills, args.prazo, args.assinatura,
                            args.sem_a_definir, av)
            _gravar(args.saida, pedido)
            if args.md:
                args.md.write_text(pedido_em_md(pedido), encoding="utf-8")
            print(json.dumps({"pedido": str(args.saida), "documentos": len(pedido["documentos"]),
                              "obrigatorios": sum(1 for d in pedido["documentos"] if d["obrigatorio"]),
                              "avisos": pedido["avisos"], "aprovado": False}, ensure_ascii=False, indent=2))
            return 0
        if args.comando == "modelo":
            _gravar(args.saida, {"pops": [{"codigo": "FIS-63"}, {"codigo": "DP-11"}], "_exemplo": "Tech Fictícia Ltda"})
            print(args.saida)
            return 0
        pedido = _ler_json(args.pedido)
        if args.comando == "aprovar":
            registro = aprovar(pedido, args.por, args.texto, args.em)
            _gravar(args.pedido, pedido)
            print(json.dumps({"aprovado": True, **registro}, ensure_ascii=False, indent=2))
            return 0
        registro = marcar_enviado(pedido, args.canal, args.quando, args.via)
        _gravar(args.pedido, pedido)
        print(json.dumps({"enviado": True, **registro}, ensure_ascii=False, indent=2))
        return 0
    except ErroPedido as e:
        print(f"ERRO: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

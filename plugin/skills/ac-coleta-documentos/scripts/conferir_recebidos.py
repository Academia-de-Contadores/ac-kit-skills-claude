#!/usr/bin/env python3
"""Controla o que o cliente mandou contra o pedido de documentos.

Lista os arquivos da pasta de entradas do mês (sha256 e tamanho), casa cada um
com um documento do pedido e dá a situação de cada item: recebido, ilegivel,
faltando ou extra (arquivo que não é de nenhum documento). O casamento vem do
mapa que a IA grava depois de abrir cada arquivo; sem mapa, vale o nome
parecido, marcado "casado pelo nome, conferir". A cobrança só fala do que
falta ou veio ilegível e exige aprovação da contadora antes de ser enviada
(mesmo esquema do pedido: `montar_pedido.py aprovar` e `marcar-enviado`).

Uso:
  conferir --pedido pedido.json --pasta <entradas do mês> [--mapa recebidos.json]
           --saida controle.json [--md controle.md]
  cobranca --controle controle.json [--prazo AAAA-MM-DD] [--assinatura "Nome"]
           [--saida cobranca.json] [--md cobranca.md]
  registrar-no-pacote --controle controle.json --pacote <pasta do pacote do POP>
           [--pop COD] [--pasta <entradas>] [--incluir-casados-pelo-nome]
  modelo --saida recebidos.modelo.json   (exemplo do mapa)

Mapa (recebidos.json): lista, ou objeto com `recebidos`, de itens
{"documento": "D1 ou nome", "arquivo": "caminho dentro da pasta" (ou "arquivos": [...]),
 "legivel": true|false, "observacao": "texto"}.
Só biblioteca padrão.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import montar_pedido as mp  # noqa: E402
from pacote_entrega import registrar_entrada  # noqa: E402

GENERICAS = {"foto", "pdf", "imagem", "ou", "cada", "frente", "verso", "mes", "arquivo", "doc", "scan"}


class ErroControle(Exception):
    pass


def sha256(caminho: Path) -> str:
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def listar_arquivos(pasta: Path, ignorar: set[Path]) -> list[dict]:
    if not pasta.is_dir():
        raise ErroControle(f"pasta de entradas não encontrada: {pasta}")
    saida = []
    for arq in sorted(p for p in pasta.rglob("*") if p.is_file()):
        rel = arq.relative_to(pasta)
        if any(parte.startswith(".") for parte in rel.parts) or arq.resolve() in ignorar:
            continue
        saida.append({"arquivo": rel.as_posix(), "sha256": sha256(arq), "bytes": arq.stat().st_size})
    return saida


def _tokens(texto: str, de_arquivo: bool = False) -> set[str]:
    t = mp.sem_acento(texto).lower()
    if de_arquivo:
        t = re.sub(r"\.[a-z0-9]{2,5}$", "", t)
    else:
        t = re.sub(r"\([^)]*\)", " ", t)
    palavras = re.findall(r"[a-z]+|\d+", t)
    return {p for p in palavras if p not in mp.ARTIGOS and p not in GENERICAS and not p.isdigit() and len(p) > 1}


def _igual(a: str, b: str) -> bool:
    return a == b or (min(len(a), len(b)) >= 4 and (a.startswith(b) or b.startswith(a)))


def _sobreposicao(arq: set[str], doc: set[str]) -> int:
    return sum(1 for t in arq if any(_igual(t, d) for d in doc))


def casar_por_nome(arquivo: str, docs: list[dict]) -> tuple[dict | None, list[str]]:
    """Devolve (documento, candidatos). Só casa se houver um vencedor claro."""
    ta = _tokens(arquivo, True)
    if not ta:
        return None, []
    pontos = []
    for d in docs:
        td = _tokens(d["nome"])
        s = _sobreposicao(ta, td)
        # o nome do arquivo todo cabe no documento, o documento todo cabe no arquivo,
        # ou há pelo menos 2 palavras em comum
        if s and (s == len(ta) or s == len(td) or s >= 2):
            pontos.append((s, d))
    if not pontos:
        return None, []
    pontos.sort(key=lambda x: -x[0])
    melhores = [d for s, d in pontos if s == pontos[0][0]]
    if len(melhores) == 1:
        return melhores[0], []
    return None, [d["id"] for d in melhores]


def ler_mapa(caminho: Path | None) -> list[dict]:
    if not caminho:
        return []
    try:
        bruto = json.loads(Path(caminho).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise ErroControle(f"não consegui ler o mapa {caminho}: {e}") from None
    if isinstance(bruto, dict):
        bruto = bruto.get("recebidos")
    if not isinstance(bruto, list):
        raise ErroControle("o mapa precisa ser uma lista (ou um objeto com `recebidos`)")
    return [i for i in bruto if isinstance(i, dict)]


def achar_documento(ref: str, docs: list[dict]) -> dict | None:
    ref = str(ref or "").strip()
    for d in docs:
        if d["id"].lower() == ref.lower():
            return d
    chave = mp.chave_documento(ref)
    for d in docs:
        if mp.chave_documento(d["nome"]) == chave:
            return d
    return None


def conferir(pedido: dict, pasta: Path, mapa: list[dict] | None = None, ignorar: set[Path] | None = None) -> dict:
    if pedido.get("tipo") != "pedido":
        raise ErroControle("o arquivo não é um pedido.json")
    docs = [d for d in pedido["documentos"] if d.get("no_pedido")]
    arquivos = listar_arquivos(pasta, ignorar or set())
    por_nome = {a["arquivo"]: a for a in arquivos}
    avisos: list[str] = []
    achados: dict[str, list[dict]] = {d["id"]: [] for d in docs}
    usados: set[str] = set()

    for item in mapa or []:
        doc = achar_documento(item.get("documento"), docs)
        if doc is None:
            avisos.append(f"mapa: documento '{item.get('documento')}' não está no pedido")
            continue
        nomes = item.get("arquivos") or ([item["arquivo"]] if item.get("arquivo") else [])
        if not nomes:
            avisos.append(f"mapa: {doc['id']} sem arquivo")
        for nome in nomes:
            nome = Path(str(nome)).as_posix()
            if nome not in por_nome:
                avisos.append(f"mapa: arquivo '{nome}' ({doc['id']}) não está na pasta; o item segue como faltando")
                continue
            a = por_nome[nome]
            achados[doc["id"]].append({**a, "casamento": "mapa", "conferir": False,
                                       "legivel": item.get("legivel"), "observacao": item.get("observacao") or ""})
            usados.add(nome)

    extras = []
    for a in arquivos:
        if a["arquivo"] in usados:
            continue
        doc, ambiguos = casar_por_nome(a["arquivo"], docs)
        if doc is not None:
            achados[doc["id"]].append({**a, "casamento": "nome", "conferir": True, "legivel": None,
                                       "observacao": "casado pelo nome, conferir"})
        else:
            motivo = ("nome combina com mais de um documento (" + ", ".join(ambiguos) + "), conferir"
                      if ambiguos else "não casa com nenhum documento do pedido")
            extras.append({**a, "situacao": "extra", "motivo": motivo})

    itens = []
    for d in docs:
        arqs = achados[d["id"]]
        if not arqs:
            situacao = "faltando"
        elif all(x["legivel"] is False for x in arqs):
            situacao = "ilegivel"
        else:
            situacao = "recebido"
        itens.append({"id": d["id"], "nome": d["nome"], "obrigatorio": d["obrigatorio"],
                      "pops": [s["pop"] for s in d["servem"]], "situacao": situacao, "arquivos": arqs})
    if not pedido.get("envios"):
        avisos.append("o pedido não consta como enviado (marcar-enviado); confira se o cliente recebeu")
    resumo = {
        "recebidos": sum(i["situacao"] == "recebido" for i in itens),
        "ilegiveis": sum(i["situacao"] == "ilegivel" for i in itens),
        "faltando": sum(i["situacao"] == "faltando" for i in itens),
        "extras": len(extras),
        "obrigatorios_pendentes": sum(1 for i in itens if i["obrigatorio"] and i["situacao"] in ("faltando", "ilegivel")),
        "casados_pelo_nome": sum(1 for i in itens for x in i["arquivos"] if x["conferir"]),
    }
    return {"versao": mp.VERSAO, "tipo": "controle", "cliente": pedido["cliente"],
            "competencia": pedido["competencia"], "pedido_hash": pedido.get("hash_conteudo"),
            "pasta": str(pasta), "itens": itens, "extras": extras, "resumo": resumo, "avisos": avisos}


def controle_em_md(c: dict) -> str:
    r = c["resumo"]
    L = [f"# Controle de documentos: {c['cliente'].get('razao_social')} · {mp.competencia_extenso(c['competencia'])}", "",
         f"Recebidos: {r['recebidos']} · Ilegíveis: {r['ilegiveis']} · Faltando: {r['faltando']} · "
         f"Extras: {r['extras']} · Obrigatórios pendentes: {r['obrigatorios_pendentes']}", ""]
    if c["avisos"]:
        L += ["## Avisos", ""] + [f"- {a}" for a in c["avisos"]] + [""]
    L += ["| Documento | Obrigatório | POPs | Situação | Arquivos |", "|---|---|---|---|---|"]
    for i in c["itens"]:
        arqs = "; ".join(x["arquivo"] + (" (casado pelo nome, conferir)" if x["conferir"] else "") for x in i["arquivos"]) or "-"
        L.append(f"| {i['nome']} | {'sim' if i['obrigatorio'] else 'não'} | {', '.join(i['pops'])} | {i['situacao']} | {arqs} |")
    if c["extras"]:
        L += ["", "## Extras", ""] + [f"- {e['arquivo']}: {e['motivo']}" for e in c["extras"]]
    return "\n".join(L) + "\n"


def cobranca(controle: dict, prazo: str | None = None, assinatura: str | None = None) -> dict | None:
    """Pedido de cobrança (mesmo formato do pedido, para aprovar e marcar enviado)."""
    pend = [i for i in controle["itens"] if i["situacao"] in ("faltando", "ilegivel")]
    if not pend:
        return None
    cliente = controle["cliente"]
    contato = (cliente.get("contato") or {}).get("nome") or ""
    empresa = cliente.get("nome_fantasia") or cliente.get("razao_social") or ""
    mes = mp.competencia_extenso(controle["competencia"])
    quando = f"até {mp.data_br(prazo)}" if prazo else "o quanto antes"
    ola = f"Olá, {contato}!" if contato else "Olá!"
    linhas = []
    for n, i in enumerate(pend, 1):
        motivo = ""
        if i["situacao"] == "ilegivel":
            obs = next((x["observacao"] for x in i["arquivos"] if x.get("observacao")), "")
            motivo = " (o arquivo que chegou não abriu ou está ilegível" + (f": {obs}" if obs else "") + "; pode reenviar?)"
        linhas.append(f"{n}. {i['nome']}{motivo}")
    lista = "\n".join(linhas)
    assina = assinatura or "Escritório"
    mensagens = {
        "whatsapp": (f"{ola} Ainda faltam documentos de {mes} da {empresa}. Consegue mandar {quando}?\n{lista}\n"
                     f"Sem eles não consigo fechar o mês. Se algo não existir, me avise. Obrigada!\n{assina}"),
        "email": {"assunto": f"Pendências de documentos de {mes} - {empresa}",
                  "corpo": (f"{ola}\n\nAinda faltam os documentos abaixo para fechar {mes} da {empresa}. "
                            f"Pode nos enviar {quando}?\n\n{lista}\n\nSe algum item não existir, nos avise.\n\n"
                            f"Atenciosamente,\n{assina}")},
    }
    docs = [{"id": i["id"], "nome": i["nome"], "obrigatorio": i["obrigatorio"], "no_pedido": True,
             "situacao": i["situacao"], "servem": [{"pop": p} for p in i["pops"]], "confirmar_origem": False}
            for i in pend]
    out = {"versao": mp.VERSAO, "tipo": "cobranca", "cliente": cliente, "competencia": controle["competencia"],
           "prazo": prazo, "pops": [], "documentos": docs, "avisos": [], "gate": mp.GATE, "mensagens": mensagens,
           "aprovacao": None, "aprovacoes": [], "envios": []}
    out["hash_conteudo"] = mp.hash_conteudo(out)
    return out


def cobranca_em_md(c: dict) -> str:
    m = c["mensagens"]
    return (f"# Cobrança: {c['cliente'].get('razao_social')} · {mp.competencia_extenso(c['competencia'])}\n\n"
            "Sem ok da contadora (`aprovar`), nada é enviado.\n\n## WhatsApp\n\n```\n" + m["whatsapp"] + "\n```\n\n"
            f"## E-mail\n\nAssunto: {m['email']['assunto']}\n\n```\n" + m["email"]["corpo"] + "\n```\n")


def registrar_no_pacote(controle: dict, pacote: Path, pop: str | None = None, pasta: Path | None = None,
                        incluir_nome: bool = False) -> dict:
    pop = (pop or Path(pacote).name).upper()
    base = Path(pasta or controle["pasta"])
    if not any(pop in i["pops"] for i in controle["itens"]):
        raise ErroControle(f"nenhum documento do controle serve ao POP {pop}")
    registrados, pulados = [], []
    for i in controle["itens"]:
        if pop not in i["pops"]:
            continue
        if i["situacao"] != "recebido":
            pulados.append({"documento": i["nome"], "motivo": i["situacao"]})
            continue
        for x in i["arquivos"]:
            if x.get("legivel") is False:
                pulados.append({"documento": i["nome"], "arquivo": x["arquivo"], "motivo": "ilegível"})
            elif x["conferir"] and not incluir_nome:
                pulados.append({"documento": i["nome"], "arquivo": x["arquivo"], "motivo": "casado pelo nome, conferir"})
            else:
                origem = base / x["arquivo"]
                if not origem.is_file():
                    raise ErroControle(f"arquivo sumiu da pasta: {origem}")
                if sha256(origem) != x["sha256"]:
                    raise ErroControle(f"{x['arquivo']} mudou depois da conferência; confira de novo")
                registrados.append(registrar_entrada(Path(pacote), origem, i["nome"]))
    return {"pop": pop, "registrados": registrados, "pulados": pulados}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Controle dos documentos recebidos")
    sub = ap.add_subparsers(dest="comando", required=True)
    p = sub.add_parser("conferir")
    p.add_argument("--pedido", required=True, type=Path)
    p.add_argument("--pasta", required=True, type=Path)
    p.add_argument("--mapa", type=Path)
    p.add_argument("--saida", required=True, type=Path)
    p.add_argument("--md", type=Path)
    p = sub.add_parser("cobranca")
    p.add_argument("--controle", required=True, type=Path)
    p.add_argument("--prazo")
    p.add_argument("--assinatura")
    p.add_argument("--saida", type=Path)
    p.add_argument("--md", type=Path)
    p = sub.add_parser("registrar-no-pacote")
    p.add_argument("--controle", required=True, type=Path)
    p.add_argument("--pacote", required=True, type=Path)
    p.add_argument("--pop")
    p.add_argument("--pasta", type=Path)
    p.add_argument("--incluir-casados-pelo-nome", action="store_true")
    p = sub.add_parser("modelo")
    p.add_argument("--saida", required=True, type=Path)
    args = ap.parse_args(argv)
    try:
        if args.comando == "modelo":
            mp._gravar(args.saida, {"recebidos": [
                {"documento": "D1", "arquivo": "ponto-2026-11.xlsx", "legivel": True, "observacao": "Tech Fictícia, 12 colaboradores"},
                {"documento": "D2", "arquivo": "cnh-socio-a.jpg", "legivel": False, "observacao": "foto cortada, pedir outra"}]})
            print(args.saida)
            return 0
        if args.comando == "conferir":
            pedido = mp._ler_json(args.pedido)
            ignorar = {p.resolve() for p in (args.mapa,) if p}
            c = conferir(pedido, args.pasta, ler_mapa(args.mapa), ignorar)
            mp._gravar(args.saida, c)
            if args.md:
                args.md.write_text(controle_em_md(c), encoding="utf-8")
            print(json.dumps({"controle": str(args.saida), **c["resumo"], "avisos": c["avisos"]}, ensure_ascii=False, indent=2))
            return 0
        controle = mp._ler_json(args.controle)
        if args.comando == "cobranca":
            if args.prazo:
                mp.data_br(args.prazo)
            cob = cobranca(controle, args.prazo, args.assinatura)
            if cob is None:
                print(json.dumps({"cobrar": 0, "mensagem": "nada a cobrar"}, ensure_ascii=False))
                return 0
            saida = args.saida or args.controle.with_name("cobranca.json")
            mp._gravar(saida, cob)
            if args.md:
                args.md.write_text(cobranca_em_md(cob), encoding="utf-8")
            print(json.dumps({"cobranca": str(saida), "cobrar": len(cob["documentos"]), "aprovado": False,
                              "proximo_passo": "aprovar com montar_pedido.py aprovar --pedido <cobranca.json>"},
                             ensure_ascii=False, indent=2))
            return 0
        r = registrar_no_pacote(controle, args.pacote, args.pop, args.pasta, args.incluir_casados_pelo_nome)
        print(json.dumps(r, ensure_ascii=False, indent=2))
        return 0
    except (ErroControle, mp.ErroPedido) as e:
        print(f"ERRO: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

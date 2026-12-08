#!/usr/bin/env python3
"""Monta o roteiro de uma receita de portal, guarda o ok da contadora e confere a tela.

Fluxo: `montar` resolve cada "De onde vem" da receita (cliente.x pelo cadastro,
entrada.x e lote.x pelos dados) e devolve o que faltou como pergunta à
contadora. `aprovar` grava o ok dela com o hash dos valores. `conferir-tela`
compara o que a IA leu na tela antes do ato externo (gate) com o esperado e
recusa se não houver ok válido ou se algo mudou depois dele. `registrar` grava
sha256 e nome dos arquivos baixados (guia, certidão, recibo, protocolo).

No modo guiado o roteiro é escrito para a contadora clicar ("clique em",
"confira", "me avise quando"). Login é sempre dela: nada aqui pede, lê ou
guarda senha, token, código de dois fatores ou certificado.

Uso:
  roteiro_portal.py modelo --saida dados.json
  roteiro_portal.py montar --receita portais/X.md --cliente cliente.json [--dados dados.json]
                           --saida roteiro.json [--md roteiro.md] [--pop COD] [--competencia AAAA-MM]
  roteiro_portal.py aprovar --roteiro roteiro.json --por "Nome" --texto "ok, pode gerar a guia"
  roteiro_portal.py conferir-tela --roteiro roteiro.json --tela tela.json
  roteiro_portal.py registrar --roteiro roteiro.json --situacao concluido --arquivo guia.pdf [...]
  roteiro_portal.py registrar --roteiro roteiro.json --situacao parado --motivo "captcha"
  roteiro_portal.py relatorio --roteiro roteiro.json [--md relatorio.md]

dados.json (opcional): {"competencia", "pop", "entrada": {...}, "lote": {...},
"passos": {"<passo>": "valor"}}. `passos` preenche o que a receita deixou sem
origem clara. tela.json: {"<passo ou nome da tela>": "valor lido na tela"} ou
{"campos": {...}}. Saída sempre em JSON; recusa sai com código 2, divergência
com 1. Só biblioteca padrão.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cliente import validar_cliente  # noqa: E402
from receita import ler_receita, norm  # noqa: E402

VERSAO = 1
AUSENTE = object()


class ErroRoteiro(Exception):
    """Recusa ou entrada inválida; a mensagem diz o que falta."""


# ---------------------------------------------------------------- utilidades

def ler_json(caminho):
    try:
        return json.loads(Path(caminho).read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise ErroRoteiro(f"não achei {caminho}")
    except json.JSONDecodeError as erro:
        raise ErroRoteiro(f"{caminho} não é JSON válido ({erro})")


def gravar_json(caminho, dados) -> None:
    Path(caminho).write_text(json.dumps(dados, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def agora(em=None) -> str:
    return em or datetime.now().astimezone().isoformat(timespec="seconds")


def sha256_arquivo(caminho) -> str:
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(65536), b""):
            h.update(bloco)
    return h.hexdigest()


def buscar(obj, caminho: str):
    atual = obj
    for parte in re.findall(r"[^.\[\]]+", caminho):
        if isinstance(atual, dict):
            if parte not in atual:
                return AUSENTE
            atual = atual[parte]
        elif isinstance(atual, list):
            try:
                atual = atual[int(parte)]
            except (ValueError, IndexError):
                return AUSENTE
        else:
            return AUSENTE
    if atual is None or atual == "" or atual == [] or atual == {}:
        return AUSENTE
    return atual


def texto_valor(v) -> str:
    if isinstance(v, bool):
        return "sim" if v else "não"
    if isinstance(v, (dict, list)):
        return json.dumps(v, ensure_ascii=False)
    return str(v)


# ---------------------------------------------------------------- modelo de dados

def modelo_dados() -> dict:
    return {
        "_leia_me": "Exemplo com a Tech Fictícia Ltda (empresa de mentira). Copie, troque pelos dados do serviço "
                    "e apague os campos que começam com _.",
        "cliente": "tech-ficticia",
        "competencia": "2026-11",
        "pop": "FIS-34",
        "entrada": {
            "relatorio_de_notas": "relatorio-nfse-2026-11.pdf",
            "documento_do_colaborador": "Funcionário Fictício Dois",
        },
        "lote": {
            "tipo_guia": "DAM de ISS",
            "valor": "1450.00",
            "vencimento": "2026-12-10",
            "competencia": "2026-11",
        },
        "passos": {},
        "_passos": "use {\"5\": \"valor\"} para preencher o passo 5 quando a receita não diz de onde ele vem",
    }


# ---------------------------------------------------------------- montar

def _resolver(passo: dict, cliente: dict, dados: dict):
    """Devolve (status, valor, origem_resolvida, pergunta)."""
    ident = passo["passo"]
    tela = passo["tela"] or "sem nome"
    o = passo["origem"]
    tipo = o["tipo"]
    if tipo == "gate":
        return "gate", None, None, None
    if tipo == "contadora":
        return "contadora", None, "contadora", None
    if tipo == "script":
        return "script", None, "script", None
    if tipo == "vazio":
        return "sem_dado", None, None, None
    manual = (dados.get("passos") or {}).get(str(ident))
    if tipo == "ref":
        for ref in o["refs"]:
            if ref["tipo"] == "cliente":
                v = buscar(cliente, ref["campo"])
            else:
                v = buscar(dados.get(ref["tipo"]) or {}, ref["campo"])
            if v is not AUSENTE:
                return "resolvido", v, f"{ref['tipo']}.{ref['campo']}", None
        if manual not in (None, ""):
            return "resolvido", manual, f"passos.{ident}", None
        ref = o["refs"][0]
        if ref["tipo"] == "cliente":
            pergunta = (f"Passo {ident} ({tela}): o cadastro do cliente não tem '{ref['campo']}'. "
                        f"Qual é o valor? Se for dado do cliente, complete o cliente.json.")
        elif ref["tipo"] == "entrada":
            pergunta = (f"Passo {ident} ({tela}): falta o documento ou dado '{ref['campo']}'. "
                        f"Me envie, ou diga o valor (entra em dados.entrada.{ref['campo']}).")
        else:
            pergunta = (f"Passo {ident} ({tela}): falta '{ref['campo']}' do lote. "
                        f"Qual é o valor? (entra em dados.lote.{ref['campo']}).")
        return "pendente", None, o["texto"], pergunta
    # solta ou outro: só o valor informado em dados.passos resolve
    if manual not in (None, ""):
        return "resolvido", manual, f"passos.{ident}", None
    pergunta = (f"Passo {ident} ({tela}): a receita diz '{o['texto']}' sem apontar o campo. "
                f"Qual valor devo usar? (entra em dados.passos.{ident}).")
    return "pendente", None, o["texto"], pergunta


def _frase(passo: dict, modo: str, sempre: bool) -> str:
    tela, pre, valor, st, fase = passo["tela"], passo["preencher"], passo.get("valor"), passo["status"], passo["fase"]
    alvo = f"\"{tela}\""
    dado = f" Valor: {texto_valor(valor)}." if st == "resolvido" else ""
    if modo == "guiado":
        if st == "gate":
            return (f"PARE antes de clicar em {alvo}. Me diga o que a tela mostra para eu conferir com o roteiro. "
                    "Só clique quando eu responder OK.")
        if st == "contadora" or sempre:
            return f"Você faz: {tela}. {pre}.{dado} Me avise quando terminar.".replace("..", ".")
        if st == "script":
            return f"Eu confiro: {tela}. {pre}. Me mande o que a tela mostra."
        if fase == "depois_gate":
            return f"Depois do ato: {tela}. {pre}. Me avise o nome do arquivo salvo ou o número que a tela mostrar."
        return f"Clique em {alvo}. {pre}.{dado} Confira na tela e me avise quando estiver assim.".replace("..", ".")
    if st == "gate":
        return (f"Não clique em {alvo} ainda. Leia o resumo da tela, grave em tela.json e rode conferir-tela. "
                "Só aja com resultado OK.")
    if st == "contadora":
        return f"Chame a contadora: {tela}. {pre}."
    if st == "script":
        return f"Rode o script: {tela}. {pre}."
    return f"Leia o texto da página, vá para {alvo}. {pre}.{dado} Uma ação por vez.".replace("..", ".")


def montar(receita: dict, cliente: dict, dados: dict | None = None, em: str | None = None,
           pop: str | None = None, competencia: str | None = None) -> dict:
    dados = dados or {}
    problemas = validar_cliente(cliente)
    if problemas:
        raise ErroRoteiro("cliente.json inválido: " + "; ".join(problemas))
    if not receita["passos"]:
        raise ErroRoteiro("a receita não tem passos (falta a tabela); peça a receita à skill do departamento")
    modo = receita["modo"]
    passos, pendencias = [], []
    for p in receita["passos"]:
        status, valor, origem, pergunta = _resolver(p, cliente, dados)
        if p["fase"] == "gate":
            status, valor, pergunta = "gate", None, None
        item = {
            "id": p["id"], "passo": p["passo"], "tela": p["tela"], "preencher": p["preencher"],
            "origem_texto": p["origem"]["texto"], "origem": origem, "status": status,
            "fase": p["fase"], "ato_externo": p["ato_externo"],
        }
        if status == "resolvido":
            item["valor"] = valor
        if pergunta:
            item["pergunta"] = pergunta
            pendencias.append({"passo": p["passo"], "pergunta": pergunta})
        item["texto"] = _frase(item, modo, receita["contadora_sempre"])
        passos.append(item)
    roteiro = {
        "versao": VERSAO,
        "gerado_em": agora(em),
        "pop": pop or dados.get("pop"),
        "competencia": competencia or dados.get("competencia"),
        "cliente": {"id": cliente.get("id"), "razao_social": cliente.get("razao_social")},
        "receita": {k: receita[k] for k in ("arquivo", "sha256", "portal", "url", "login", "modo_origem")},
        "modo": modo,
        "contadora_sempre": receita["contadora_sempre"],
        "gate": {"passo": receita["passo_gate"], "inferido": receita["gate_inferido"]},
        "saidas": receita["saidas"],
        "saidas_origem": receita["saidas_origem"],
        "passos": passos,
        "pendencias": pendencias,
        "aprovacao": None,
        "conferencias": [],
        "registros": [],
        "avisos": receita["avisos"] + [p["detalhe"] for p in receita["problemas"]],
    }
    roteiro["estado"] = estado(roteiro)
    return roteiro


# ---------------------------------------------------------------- hash e aprovação

def hash_valores(r: dict) -> str:
    base = {
        "cliente": r["cliente"]["id"], "competencia": r.get("competencia"), "portal": r["receita"]["portal"],
        "modo": r["modo"], "gate": r["gate"]["passo"],
        "passos": [[p["passo"], p["tela"], p["status"], p.get("valor")] for p in r["passos"]],
    }
    bruto = json.dumps(base, sort_keys=True, ensure_ascii=False, separators=(",", ":"), default=str)
    return hashlib.sha256(bruto.encode("utf-8")).hexdigest()


def _pendentes(r):
    return [p for p in r["passos"] if p["status"] == "pendente"]


def aprovacao_valida(r: dict) -> tuple[bool, str]:
    """Sem passo de gate não há ato externo e não se exige ok."""
    if r["gate"]["passo"] is None:
        return True, "a receita não tem ato externo"
    ap = r.get("aprovacao")
    if not ap:
        return False, "sem o ok da contadora (use aprovar)"
    if ap["hash"] != hash_valores(r):
        return False, "o roteiro mudou depois do ok da contadora; peça o ok de novo"
    return True, "ok válido"


def estado(r: dict) -> str:
    if r.get("registros"):
        return {"concluido": "concluido", "parado": "parado"}[r["registros"][-1]["situacao"]]
    if _pendentes(r):
        return "pendente_de_dados"
    if not aprovacao_valida(r)[0]:
        return "aguardando_ok"
    return "pronto_para_executar"


def aprovar(r: dict, por: str, texto: str, em: str | None = None) -> dict:
    if not (por or "").strip() or not (texto or "").strip():
        raise ErroRoteiro("o ok precisa de quem aprovou (--por) e do texto dela (--texto)")
    if r["gate"]["passo"] is None:
        raise ErroRoteiro("a receita não tem passo de ato externo; não há o que aprovar")
    pend = _pendentes(r)
    if pend:
        raise ErroRoteiro("ainda há perguntas sem resposta nos passos " + ", ".join(p["passo"] for p in pend))
    gate = next(p for p in r["passos"] if p["fase"] == "gate")
    registro = {
        "por": por.strip(), "texto": texto.strip(), "em": agora(em), "hash": hash_valores(r),
        "ato": {"passo": gate["passo"], "tela": gate["tela"]},
        "valores": [{"passo": p["passo"], "tela": p["tela"], "valor": p["valor"]}
                    for p in r["passos"] if p["status"] == "resolvido"],
    }
    r["aprovacao"] = registro
    r.setdefault("aprovacoes", []).append(registro)
    r["estado"] = estado(r)
    return {"aprovado": True, "por": registro["por"], "em": registro["em"], "hash": registro["hash"],
            "ato": registro["ato"]}


# ---------------------------------------------------------------- conferir tela

def _decimal(s):
    s = re.sub(r"\s|R\$", "", str(s))
    if re.fullmatch(r"\d{1,3}(\.\d{3})+(,\d+)?", s):
        s = s.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"\d+,\d+", s):
        s = s.replace(",", ".")
    elif not re.fullmatch(r"\d+(\.\d+)?", s):
        return None
    try:
        return Decimal(s)
    except InvalidOperation:
        return None


def _data(s):
    s = str(s).strip()
    m = re.fullmatch(r"(\d{2})/(\d{2})/(\d{4})", s) or None
    try:
        if m:
            return date(int(m.group(3)), int(m.group(2)), int(m.group(1)))
        return date.fromisoformat(s[:10]) if re.fullmatch(r"\d{4}-\d{2}-\d{2}.*", s) else None
    except ValueError:
        return None


def _mes(s):
    s = str(s).strip()
    m = re.fullmatch(r"(\d{4})-(\d{2})", s)
    if m:
        return (m.group(1), m.group(2))
    m = re.fullmatch(r"(\d{2})/(\d{4})", s)
    return (m.group(2), m.group(1)) if m else None


def iguais(esperado, lido) -> bool:
    """Compara valor esperado e lido na tela sem se importar com máscara, caixa, acento ou formato de número e data."""
    e, l = texto_valor(esperado), texto_valor(lido)
    if norm(e) == norm(l):
        return True
    de, dl = _decimal(e), _decimal(l)
    if de is not None and dl is not None:
        return de == dl
    if _mes(e) and _mes(l):
        return _mes(e) == _mes(l)
    ge, gl = _data(e), _data(l)
    if ge and gl:
        return ge == gl
    if re.fullmatch(r"[\d./\- ]+", e) and re.fullmatch(r"[\d./\- ]+", l) and re.search(r"[./\-]", e + l):
        return re.sub(r"\D", "", e) == re.sub(r"\D", "", l)
    return False


def _indice_tela(r: dict, tela: dict) -> dict:
    campos = tela.get("campos") if isinstance(tela.get("campos"), dict) else tela
    chaves = {norm(k): v for k, v in campos.items()}
    achados = {}
    for p in r["passos"]:
        for k in (str(p["passo"]), p["id"], norm(p["tela"])):
            if norm(k) in chaves:
                achados[p["passo"]] = chaves[norm(k)]
                break
    return achados


def conferir_tela(r: dict, tela: dict, em: str | None = None) -> dict:
    """Confere a tela lida pela IA com o roteiro. Grava o resultado em r["conferencias"]."""
    pend = _pendentes(r)
    if pend:
        raise ErroRoteiro("ainda há perguntas sem resposta nos passos " + ", ".join(p["passo"] for p in pend))
    ok, motivo = aprovacao_valida(r)
    if not ok:
        raise ErroRoteiro("recusado: " + motivo)
    lidos = _indice_tela(r, tela)
    diverg, conferidos = [], []
    for p in r["passos"]:
        if p["status"] != "resolvido" or p["fase"] == "depois_gate":
            continue
        if p["passo"] not in lidos:
            diverg.append({"passo": p["passo"], "campo": p["tela"], "esperado": p["valor"], "lido": None,
                           "motivo": "campo não lido na tela"})
        elif not iguais(p["valor"], lidos[p["passo"]]):
            diverg.append({"passo": p["passo"], "campo": p["tela"], "esperado": p["valor"],
                           "lido": lidos[p["passo"]], "motivo": "valor diferente"})
        else:
            conferidos.append(p["passo"])
    situacao = "DIVERGE" if diverg else "OK"
    gate = next((p for p in r["passos"] if p["fase"] == "gate"), None)
    res = {
        "situacao": situacao, "conferidos": conferidos, "divergencias": diverg,
        "instrucao": (f"pode seguir para \"{gate['tela']}\"" if situacao == "OK" and gate else
                      "sem ato externo: pode seguir" if situacao == "OK" else
                      "não faça o ato: avise a contadora, diga o campo que diverge e registre como parado"),
    }
    r["conferencias"].append({"em": agora(em), "situacao": situacao, "hash": hash_valores(r),
                              "divergencias": diverg})
    return res


# ---------------------------------------------------------------- registrar

def registrar(r: dict, situacao: str, arquivos: list[str], motivo: str | None = None, em: str | None = None) -> dict:
    if situacao not in ("concluido", "parado"):
        raise ErroRoteiro("situação deve ser concluido ou parado")
    if situacao == "parado":
        if not (motivo or "").strip():
            raise ErroRoteiro("parado precisa do motivo (--motivo)")
        reg = {"situacao": "parado", "motivo": motivo.strip(), "em": agora(em), "arquivos": []}
        r["registros"].append(reg)
        r["estado"] = estado(r)
        return reg
    pend = _pendentes(r)
    if pend:
        raise ErroRoteiro("recusado: ainda há perguntas sem resposta nos passos " + ", ".join(p["passo"] for p in pend))
    ok, m = aprovacao_valida(r)
    if not ok:
        raise ErroRoteiro("recusado: " + m)
    if r["gate"]["passo"] is not None:
        ultima = r["conferencias"][-1] if r["conferencias"] else None
        if not ultima or ultima["situacao"] != "OK" or ultima["hash"] != hash_valores(r):
            raise ErroRoteiro("recusado: falta a conferência da tela com resultado OK (conferir-tela) "
                              "para o roteiro como está")
    if not arquivos and r["saidas_origem"] == "frontmatter" and r["saidas"]:
        raise ErroRoteiro("recusado: a receita espera arquivos (" + "; ".join(r["saidas"]) + "); passe --arquivo")
    lista = []
    for a in arquivos:
        p = Path(a)
        if not p.is_file():
            raise ErroRoteiro(f"não achei o arquivo {a}")
        lista.append({"nome": p.name, "sha256": sha256_arquivo(p), "bytes": p.stat().st_size})
    reg = {"situacao": "concluido", "em": agora(em), "arquivos": lista}
    if not lista:
        reg["aviso"] = "concluído sem arquivo de evidência; anote o número ou protocolo no entrega.md"
    r["registros"].append(reg)
    r["estado"] = estado(r)
    return reg


# ---------------------------------------------------------------- relatório e roteiro em Markdown

def relatorio(r: dict) -> dict:
    ap = r.get("aprovacao")
    ultimo = r["registros"][-1] if r["registros"] else None
    conf = r["conferencias"][-1] if r["conferencias"] else None
    linhas = [f"Portal: {r['receita']['portal']} ({r['modo']})",
              f"Cliente: {r['cliente']['razao_social']}" + (f", competência {r['competencia']}" if r.get("competencia") else ""),
              f"Situação: {estado(r).replace('_', ' ')}"]
    if ap:
        linhas.append(f"Ok da contadora: {ap['por']} em {ap['em']}: \"{ap['texto']}\" (hash {ap['hash'][:12]})")
    elif r["gate"]["passo"]:
        linhas.append("Ok da contadora: ainda não")
    if conf:
        linhas.append(f"Conferência da tela: {conf['situacao']} em {conf['em']}")
    if ultimo:
        if ultimo["situacao"] == "parado":
            linhas.append(f"Parado: {ultimo['motivo']}")
        for a in ultimo["arquivos"]:
            linhas.append(f"Arquivo: {a['nome']} (sha256 {a['sha256']})")
    for p in r["pendencias"] if _pendentes(r) else []:
        linhas.append(f"Pergunta: {p['pergunta']}")
    return {"estado": estado(r), "texto": "\n".join(f"- {l}" for l in linhas)}


def roteiro_md(r: dict) -> str:
    out = [f"# Roteiro: {r['receita']['portal']}", "",
           f"- Cliente: {r['cliente']['razao_social']}",
           f"- Modo: {r['modo']}" + (" (a contadora faz tudo; a IA só orienta e confere)" if r["contadora_sempre"] else ""),
           f"- Endereço: {r['receita']['url'] or 'veja a receita'}"]
    login = ", ".join(r["receita"]["login"]) or "o login que a contadora já usa"
    out += [f"- Login: sempre da contadora ({login}). Nunca me passe senha, código ou certificado.", ""]
    if r["pendencias"]:
        out += ["## Perguntas antes de começar", ""]
        out += [f"{i}. {p['pergunta']}" for i, p in enumerate(r["pendencias"], 1)] + [""]
    out += ["## Passos", ""]
    for p in r["passos"]:
        out.append(f"{p['passo']}. {p['texto']}")
    if r["saidas"]:
        out += ["", "## Arquivos esperados", ""] + [f"- {s}" for s in r["saidas"]]
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------- linha de comando

def _salvar(r, caminho, saida=None):
    gravar_json(saida or caminho, r)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Roteiro de portal: montar, aprovar, conferir a tela e registrar.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("modelo")
    s.add_argument("--saida", required=True)
    s = sub.add_parser("montar")
    s.add_argument("--receita", required=True)
    s.add_argument("--cliente", required=True)
    s.add_argument("--dados")
    s.add_argument("--saida", required=True)
    s.add_argument("--md")
    s.add_argument("--pop")
    s.add_argument("--competencia")
    s = sub.add_parser("aprovar")
    s.add_argument("--roteiro", required=True)
    s.add_argument("--por", required=True)
    s.add_argument("--texto", required=True)
    s = sub.add_parser("conferir-tela")
    s.add_argument("--roteiro", required=True)
    s.add_argument("--tela", required=True)
    s = sub.add_parser("registrar")
    s.add_argument("--roteiro", required=True)
    s.add_argument("--situacao", required=True, choices=["concluido", "parado"])
    s.add_argument("--arquivo", nargs="+", action="extend", default=[])
    s.add_argument("--motivo")
    s = sub.add_parser("relatorio")
    s.add_argument("--roteiro", required=True)
    s.add_argument("--md")
    args = ap.parse_args(argv)

    try:
        if args.cmd == "modelo":
            gravar_json(args.saida, modelo_dados())
            saida, codigo = {"gravado": args.saida}, 0
        elif args.cmd == "montar":
            receita = ler_receita(args.receita)
            cliente = ler_json(args.cliente)
            dados = ler_json(args.dados) if args.dados else {}
            r = montar(receita, cliente, dados, pop=args.pop, competencia=args.competencia)
            gravar_json(args.saida, r)
            if args.md:
                Path(args.md).write_text(roteiro_md(r), encoding="utf-8")
            saida = {"estado": r["estado"], "modo": r["modo"], "passo_gate": r["gate"]["passo"],
                     "pendencias": r["pendencias"], "avisos": r["avisos"], "roteiro": args.saida}
            codigo = 0
        else:
            r = ler_json(args.roteiro)
            if args.cmd == "aprovar":
                saida = aprovar(r, args.por, args.texto)
                gravar_json(args.roteiro, r)
                codigo = 0
            elif args.cmd == "conferir-tela":
                saida = conferir_tela(r, ler_json(args.tela))
                codigo = 0 if saida["situacao"] == "OK" else 1
                gravar_json(args.roteiro, r)
            elif args.cmd == "registrar":
                saida = registrar(r, args.situacao, args.arquivo, args.motivo)
                gravar_json(args.roteiro, r)
                codigo = 0
            else:
                saida = relatorio(r)
                if args.md:
                    Path(args.md).write_text(saida["texto"] + "\n", encoding="utf-8")
                codigo = 0
    except ErroRoteiro as erro:
        print(json.dumps({"situacao": "RECUSADO", "motivo": str(erro)}, ensure_ascii=False, indent=2))
        return 2
    print(json.dumps(saida, ensure_ascii=False, indent=2))
    return codigo


if __name__ == "__main__":
    sys.exit(main())

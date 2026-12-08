#!/usr/bin/env python3
"""Calendário do mês de um cliente: quais POPs rodam para ele e em que ordem.

Lê o cadastro do cliente (`Clientes/<cliente>/cliente.json`, conferido pelo
scripts/cliente.py desta skill) e o references/mapa-pops.csv desta skill, que
traz de cada ficha o aplica_a, a executora, o meio, o ato externo e o
passa_para. Funciona com a skill instalada, sem o repositório.

Quem entra:
- POP com aplica_a.periodicidade mensal, trimestral ou anual, que vale para o
  regime, as condições e o mês do cliente (cliente.aplica() do scripts/cliente.py);
- POP por evento ou sob demanda que vale para o cliente aparece numa lista à
  parte (roda quando o fato acontece);
- POP ainda sem aplica_a não entra: o total aparece no fim, por departamento;
- rotina interna do escritório (Comercial, Gestão e Estratégia, Pessoas e
  Liderança, Marketing, IA e Sistemas, P&D e o financeiro do próprio
  escritório) sem regime nem condição do cliente não entra no calendário do
  cliente (use --incluir-internos para ver).

Ordem: dia limite (sem dia no fim), depois quem passa para quem (um POP vem
antes do POP que ele cita em passa_para, dentro do mesmo dia) e depois o código.

Uso:
  python3 scripts/calendario_mes.py --cliente <cliente.json> --competencia AAAA-MM \\
      [--md calendario.md] [--json calendario.json] [--mapa references/mapa-pops.csv] \\
      [--incluir-internos]

Sem --md e sem --json, imprime o calendário em Markdown. Só biblioteca padrão.
"""
from __future__ import annotations

import argparse
import csv
import importlib.util
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
MAPA = AQUI.parent / "references" / "mapa-pops.csv"
COLUNAS = ("executora", "meio_tipo", "periodicidade", "meses", "dia_limite", "regimes", "condicoes",
           "ato_externo", "passa_para")
PERIODICAS = ("mensal", "trimestral", "anual")
EVENTUAIS = ("evento", "sob_demanda")
# Departamentos cujos POPs são rotina do próprio escritório. Só ficam fora do
# calendário do cliente quando a ficha não cita regime nem condição do cliente
# (ex.: o BPO do cliente, com a condição cliente_bpo, entra).
INTERNOS = ("Comercial", "Gestão e Estratégia", "Pessoas e Liderança", "Marketing", "IA e Sistemas",
            "P&D", "Financeiro e BPO")
RE_COMPETENCIA = re.compile(r"^\d{4}-(0[1-9]|1[0-2])$")
RE_CODIGO = re.compile(r"\b([A-Z]{2,4})-(\d{2,3})\b")
MESES = ("janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro",
         "outubro", "novembro", "dezembro")


def carregar_cliente_py():
    """O cliente.py desta skill (cópia de escritorio/comum/cliente.py)."""
    nome = "cliente_escritorio_calendario"
    if nome in sys.modules:
        return sys.modules[nome]
    caminho = AQUI / "cliente.py"
    if not caminho.is_file():
        raise SystemExit("scripts/cliente.py não encontrado ao lado deste script")
    spec = importlib.util.spec_from_file_location(nome, caminho)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[nome] = mod
    spec.loader.exec_module(mod)
    return mod


def chave_codigo(codigo: str) -> tuple:
    m = RE_CODIGO.fullmatch(codigo or "")
    return (m.group(1), int(m.group(2))) if m else (codigo or "", 0)


def _itens(texto: str) -> list[str]:
    return [p.strip() for p in str(texto or "").split(";") if p.strip()]


def ler_linha(l: dict) -> dict:
    """Uma linha do mapa-pops.csv com as colunas de máquina já convertidas."""
    avisos = []
    meses = []
    for m in _itens(l.get("meses")):
        try:
            meses.append(int(m))
        except ValueError:
            avisos.append(f"mês '{m}' inválido no aplica_a")
    dia = str(l.get("dia_limite") or "").strip()
    try:
        dia_limite = int(dia) if dia else None
    except ValueError:
        dia_limite = None
        avisos.append(f"dia_limite '{dia}' inválido no aplica_a")
    passa = " ".join(str(l.get("passa_para") or "").split())
    return {
        "codigo": l.get("codigo", ""),
        "titulo": l.get("titulo", ""),
        "departamento": l.get("departamento", ""),
        "skill_departamento": l.get("skill_departamento", ""),
        "executora": l.get("executora") or l.get("skill_executora") or "",
        "nivel": l.get("nivel", ""),
        "meio_tipo": l.get("meio_tipo", ""),
        "periodicidade": (l.get("periodicidade") or "").strip() or None,
        "meses": meses,
        "dia_limite": dia_limite,
        "regimes": _itens(l.get("regimes")),
        "condicoes": _itens(l.get("condicoes")),
        "ato_externo": {"true": True, "false": False}.get(str(l.get("ato_externo") or "").strip().lower()),
        "passa_para": passa,
        "passa_para_codigos": [f"{a}-{b}" for a, b in RE_CODIGO.findall(passa)],
        "avisos": avisos,
    }


def ler_mapa(caminho: str | Path = MAPA) -> list[dict]:
    caminho = Path(caminho)
    if not caminho.is_file():
        raise SystemExit(f"mapa não encontrado: {caminho.name} (rode gerar_mapa_pops.py no ac-skills)")
    with caminho.open(encoding="utf-8") as f:
        leitor = csv.DictReader(f)
        faltam = [c for c in COLUNAS if c not in (leitor.fieldnames or [])]
        if faltam:
            raise SystemExit(f"{caminho.name} sem as colunas {', '.join(faltam)}: o mapa é anterior ao "
                             "calendário; atualize a skill ou rode gerar_mapa_pops.py no ac-skills")
        return [ler_linha(l) for l in leitor]


def interno(pop: dict) -> bool:
    return pop["departamento"] in INTERNOS and not pop["regimes"] and not pop["condicoes"]


def _aplica_a(pop: dict) -> dict:
    return {k: pop[k] for k in ("periodicidade", "meses", "dia_limite", "regimes", "condicoes")}


def por_que(pop: dict) -> str:
    """Por que o POP vale para o cliente, em uma linha."""
    partes = [f"regime {', '.join(pop['regimes'])}" if pop["regimes"] else "todos os regimes"]
    if pop["condicoes"]:
        partes.append("condições: " + ", ".join(pop["condicoes"]))
    if pop["meses"]:
        partes.append("meses: " + ", ".join(str(m) for m in pop["meses"]))
    return "; ".join(partes)


def _topologica(grupo: list[dict]) -> list[dict]:
    """Ordena um grupo do mesmo dia: quem passa para outro vem antes; empate pelo código."""
    por_codigo = {p["codigo"]: p for p in grupo}
    antes = {c: set() for c in por_codigo}
    for p in grupo:
        for destino in p["passa_para_codigos"]:
            if destino in por_codigo and destino != p["codigo"]:
                antes[destino].add(p["codigo"])
    saida, feitos, pendentes = [], set(), set(por_codigo)
    while pendentes:
        livres = [c for c in pendentes if antes[c] <= feitos]
        escolhido = min(livres or pendentes, key=chave_codigo)  # sem livre: ciclo; quebra pelo código
        saida.append(por_codigo[escolhido])
        feitos.add(escolhido)
        pendentes.discard(escolhido)
    return saida


def ordenar(itens: list[dict]) -> list[dict]:
    grupos: dict = {}
    for p in itens:
        grupos.setdefault(p["dia_limite"], []).append(p)
    ordem = []
    for dia in sorted(grupos, key=lambda d: (d is None, d or 0)):
        ordem += _topologica(grupos[dia])
    return ordem


def _resumo_pop(pop: dict, extra: dict | None = None) -> dict:
    base = {k: pop[k] for k in ("codigo", "titulo", "departamento", "skill_departamento", "executora", "nivel",
                                "meio_tipo", "periodicidade", "meses", "dia_limite", "regimes", "condicoes",
                                "ato_externo", "passa_para")}
    return {**base, **(extra or {})}


def montar(cliente: dict, competencia: str, linhas: list[dict], incluir_internos: bool = False) -> dict:
    """Monta o calendário (dicionário pronto para JSON)."""
    if not RE_COMPETENCIA.match(competencia or ""):
        raise ValueError(f"competência inválida: {competencia} (use AAAA-MM)")
    cli = carregar_cliente_py()
    mes = int(competencia[5:7])
    no_mes, eventuais, sem_aplica, internos, avisos = [], [], [], [], []
    fora = 0
    for pop in linhas:
        avisos += [f"{pop['codigo']}: {a}" for a in pop["avisos"]]
        if not pop["periodicidade"]:
            sem_aplica.append(pop)
            continue
        if pop["periodicidade"] not in PERIODICAS + EVENTUAIS:
            avisos.append(f"{pop['codigo']}: periodicidade '{pop['periodicidade']}' fora do vocabulário; "
                          "o POP ficou fora do calendário")
            sem_aplica.append(pop)
            continue
        if interno(pop) and not incluir_internos:
            internos.append(pop)
            continue
        desconhecidas = [c for c in pop["condicoes"] if c not in cli.CONDICOES]
        if desconhecidas:
            avisos.append(f"{pop['codigo']}: condição fora do vocabulário ({', '.join(desconhecidas)}); "
                          "o POP só entra quando o cadastro tiver essa condição")
        if pop["periodicidade"] in EVENTUAIS:
            if cli.aplica(_aplica_a(pop), cliente):
                eventuais.append(pop)
            else:
                fora += 1
            continue
        if not cli.aplica(_aplica_a(pop), cliente, mes):
            fora += 1
            continue
        if pop["periodicidade"] in ("trimestral", "anual") and not pop["meses"]:
            avisos.append(f"{pop['codigo']}: periodicidade {pop['periodicidade']} sem meses na ficha; "
                          "confira se o POP roda neste mês")
        no_mes.append(pop)

    ordem = ordenar(no_mes)
    no_calendario = {p["codigo"] for p in ordem}
    recebe = {c: [] for c in no_calendario}
    for p in ordem:
        for destino in p["passa_para_codigos"]:
            if destino in recebe and destino != p["codigo"]:
                recebe[destino].append(p["codigo"])
    itens = [_resumo_pop(p, {
        "ordem": n,
        "por_que": por_que(p),
        "passa_para_no_mes": [c for c in p["passa_para_codigos"] if c in no_calendario and c != p["codigo"]],
        "recebe_de": sorted(recebe[p["codigo"]], key=chave_codigo),
    }) for n, p in enumerate(ordem, 1)]
    por_dep: dict[str, int] = {}
    for p in sem_aplica:
        por_dep[p["departamento"]] = por_dep.get(p["departamento"], 0) + 1
    return {
        "gerado_por": "calendario_mes.py",
        "cliente": {"id": cliente.get("id"), "razao_social": cliente.get("razao_social"),
                    "regime": cliente.get("regime"), "condicoes": sorted(cli.condicoes(cliente) - {cliente.get("regime")})},
        "competencia": competencia,
        "total_pops_no_mapa": len(linhas),
        "itens": itens,
        "por_evento_ou_sob_demanda": [_resumo_pop(p, {"por_que": por_que(p)})
                                      for p in sorted(eventuais, key=lambda x: chave_codigo(x["codigo"]))],
        "sem_aplica_a": {"total": len(sem_aplica),
                         "por_departamento": dict(sorted(por_dep.items(), key=lambda kv: (-kv[1], kv[0])))},
        "internos_do_escritorio": len(internos),
        "nao_valem_para_o_cliente": fora,
        "avisos": avisos,
    }


def _pops(n: int) -> str:
    return f"{n} POP" if n == 1 else f"{n} POPs"


def _sim(valor) -> str:
    return "sim" if valor is True else "não" if valor is False else "?"


def _titulo(texto) -> str:
    """'Checklist | Documentos' vira 'Checklist: Documentos' (a barra quebraria a tabela)."""
    return str(texto).replace(" | ", ": ")


def _celula(texto) -> str:
    return str(texto).replace("|", "/").replace("\n", " ")


def markdown(cal: dict) -> str:
    ano, mes = cal["competencia"].split("-")
    cli = cal["cliente"]
    sem = cal["sem_aplica_a"]
    linhas = [
        f"# Calendário de {MESES[int(mes) - 1]}/{ano} · {cli['razao_social']}",
        "",
        f"Gerado por `scripts/calendario_mes.py` (skill ac-assistente-escritorio) a partir do cadastro "
        f"`{cli['id']}` (regime {cli['regime']}) e do mapa dos POPs ({_pops(cal['total_pops_no_mapa'])}).",
        "",
        f"- Rodam neste mês: **{_pops(len(cal['itens']))}**.",
        f"- Por evento ou sob demanda, valem para este cliente: {len(cal['por_evento_ou_sob_demanda'])}.",
        f"- Ainda sem `aplica_a` na ficha: **{sem['total']} de {cal['total_pops_no_mapa']}** "
        "(não entram no calendário até o departamento preencher).",
        f"- Rotinas internas do escritório fora deste calendário: {cal['internos_do_escritorio']}.",
        f"- Não valem para este cliente (regime, condição ou mês): {cal['nao_valem_para_o_cliente']}.",
        "",
        "## Rodam neste mês, em ordem",
        "",
    ]
    if cal["itens"]:
        linhas += ["| Ordem | Dia limite | POP | O que é | Skill | Executora | Meio | Ato externo | Depois vem |",
                   "|---|---|---|---|---|---|---|---|---|"]
        for it in cal["itens"]:
            linhas.append("| " + " | ".join(_celula(x) for x in (
                it["ordem"], it["dia_limite"] if it["dia_limite"] is not None else "sem dia",
                it["codigo"], _titulo(it["titulo"]), it["skill_departamento"], it["executora"] or "-",
                it["meio_tipo"] or "-", _sim(it["ato_externo"]),
                ", ".join(it["passa_para_no_mes"]) or "-")) + " |")
        linhas += ["", "Por que cada um vale para este cliente:", ""]
        linhas += [f"- {it['codigo']}: {it['por_que']}." for it in cal["itens"]]
    else:
        linhas.append("Nenhum POP com `aplica_a` preenchido vale para este cliente neste mês.")
    linhas += ["", "## Por evento ou sob demanda", ""]
    if cal["por_evento_ou_sob_demanda"]:
        linhas += [f"- {p['codigo']} {_titulo(p['titulo'])} ({p['periodicidade'].replace('_', ' ')}; {p['por_que']})"
                   for p in cal["por_evento_ou_sob_demanda"]]
    else:
        linhas.append("Nenhum.")
    linhas += ["", "## Ainda sem aplica_a", ""]
    if sem["total"]:
        linhas += ["| Departamento | POPs sem aplica_a |", "|---|---|"]
        linhas += [f"| {d} | {n} |" for d, n in sem["por_departamento"].items()]
    else:
        linhas.append("Todos os POPs têm `aplica_a`.")
    if cal["avisos"]:
        linhas += ["", "## Avisos", ""] + [f"- {a}" for a in cal["avisos"]]
    linhas += [
        "",
        "## Como usar",
        "",
        "- O dia limite é o da ficha (`aplica_a.dia_limite`), só preenchido quando há fonte. "
        "Confira na ficha do POP de qual mês é o prazo.",
        "- Cada POP segue o fluxo do roteador: pedir os documentos, fazer, fechar o pacote de entrega. "
        "Ato externo só com o ok da contadora.",
        "- Os documentos a pedir ao cliente estão nas entradas de cada ficha (as de origem `cliente`).",
        "",
    ]
    return "\n".join(linhas)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Calendário do mês de um cliente: quais POPs rodam e em que ordem.")
    ap.add_argument("--cliente", required=True, type=Path, help="cliente.json (cadastro único)")
    ap.add_argument("--competencia", required=True, help="AAAA-MM")
    ap.add_argument("--md", type=Path, help="grava o calendário em Markdown neste arquivo")
    ap.add_argument("--json", type=Path, help="grava o calendário em JSON neste arquivo")
    ap.add_argument("--mapa", type=Path, default=MAPA, help="mapa-pops.csv (padrão: o desta skill)")
    ap.add_argument("--incluir-internos", action="store_true",
                    help="inclui as rotinas internas do escritório no calendário")
    args = ap.parse_args(argv)
    if not RE_COMPETENCIA.match(args.competencia):
        ap.error("--competencia precisa ser AAAA-MM")
    cli = carregar_cliente_py()
    try:
        dados = cli.carregar(args.cliente)
    except (OSError, json.JSONDecodeError) as erro:
        print(f"não consegui ler o cadastro {args.cliente.name}: {erro}", file=sys.stderr)
        return 2
    erros = cli.validar_cliente(dados)
    if erros:
        print(f"cadastro {args.cliente.name} com erro; corrija antes de montar o calendário:", file=sys.stderr)
        for e in erros:
            print(f"- {e}", file=sys.stderr)
        return 2
    cal = montar(dados, args.competencia, ler_mapa(args.mapa), args.incluir_internos)
    texto = markdown(cal)
    if args.md:
        args.md.write_text(texto, encoding="utf-8")
    if args.json:
        args.json.write_text(json.dumps(cal, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.md or args.json:
        print(f"{cal['cliente']['id']} {cal['competencia']}: {len(cal['itens'])} POPs no mês, "
              f"{len(cal['por_evento_ou_sob_demanda'])} por evento, {cal['sem_aplica_a']['total']} sem aplica_a.")
    else:
        sys.stdout.write(texto)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

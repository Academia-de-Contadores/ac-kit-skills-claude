#!/usr/bin/env python3
"""Receita do MEI mês a mês, acumulado e excesso sobre o limite do ano (SOC-27 e SOC-22).

Uso:
    python3 scripts/limite_mei.py receitas.csv --ano 2026
    python3 scripts/limite_mei.py receitas.csv --ano 2026 --mes-inicio 4 --json
    python3 scripts/limite_mei.py receitas.csv --ano 2027 --condicao-confirmada

receitas.csv: o modelo `modelos/faturamento-mes-a-mes.exemplo.csv` (mes;faturamento;fonte,
separado por ponto e vírgula, linhas com # ignoradas, mes AAAA-MM, valor 4000,00).

O limite e as faixas vêm de `dados/mei-limites-2026.json`. Ano sem limite conferido:
o script para e diz o que falta. Ano com limite condicional (2027, LC 238/2026, art. 3º):
o script só usa com --condicao-confirmada, depois de a contadora conferir a condição. O script só mede: o efeito do desenquadramento e a
data da comunicação são decisão da contadora, conferida na fonte citada.
Só biblioteca padrão.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

AQUI = Path(__file__).resolve().parent
DADOS = AQUI.parent / "dados" / "mei-limites-2026.json"
CENTAVO = Decimal("0.01")


class ErroEntrada(ValueError):
    pass


def valor(texto: str) -> Decimal:
    t = str(texto).strip().replace("R$", "").replace(" ", "")
    if "," in t:
        t = t.replace(".", "").replace(",", ".")
    try:
        v = Decimal(t)
    except InvalidOperation as e:
        raise ErroEntrada(f"valor inválido: {texto!r}") from e
    if v < 0:
        raise ErroEntrada(f"valor negativo: {texto!r}")
    return v.quantize(CENTAVO, ROUND_HALF_UP)


def ler_receitas(caminho: Path) -> list[dict]:
    linhas = [l for l in Path(caminho).read_text(encoding="utf-8").splitlines() if l.strip() and not l.lstrip().startswith("#")]
    leitor = csv.DictReader(linhas, delimiter=";")
    faltam = {"mes", "faturamento"} - set(leitor.fieldnames or [])
    if faltam:
        raise ErroEntrada(f"cabeçalho sem {', '.join(sorted(faltam))} (use o modelo faturamento-mes-a-mes.exemplo.csv)")
    saida, vistos = [], set()
    for n, r in enumerate(leitor, 2):
        mes = (r.get("mes") or "").strip()
        if len(mes) != 7 or mes[4] != "-" or not (mes[:4] + mes[5:]).isdigit() or not 1 <= int(mes[5:]) <= 12:
            raise ErroEntrada(f"linha {n}: mês {mes!r} fora do formato AAAA-MM")
        if mes in vistos:
            raise ErroEntrada(f"linha {n}: mês {mes} repetido")
        vistos.add(mes)
        saida.append({"mes": mes, "faturamento": valor(r.get("faturamento", "")), "fonte": (r.get("fonte") or "").strip()})
    return sorted(saida, key=lambda r: r["mes"])


def carregar_dados(caminho: Path = DADOS) -> dict:
    return json.loads(Path(caminho).read_text(encoding="utf-8"))


def medir(receitas: list[dict], ano: int, mes_inicio: int | None = None, dados: dict | None = None,
          condicao_confirmada: bool = False) -> dict:
    dados = dados or carregar_dados()
    tabela = dados["anos"].get(str(ano))
    if not tabela:
        motivo = dados.get("anos_sem_limite_conferido", {}).get(str(ano), "sem limite na tabela")
        raise ErroEntrada(f"ano {ano} sem limite conferido: {motivo}")
    if tabela.get("estado") == "condicional" and not condicao_confirmada:
        raise ErroEntrada(f"limite de {ano} condicional ({tabela['fonte']}, LC 238/2026): {tabela.get('condicao', '')}")
    if mes_inicio is not None and not 1 <= mes_inicio <= 12:
        raise ErroEntrada("mes_inicio precisa ser de 1 a 12")
    fora = [r["mes"] for r in receitas if int(r["mes"][:4]) != ano]
    if fora:
        raise ErroEntrada(f"meses fora de {ano}: {', '.join(fora)}")
    if mes_inicio:
        antes = [r["mes"] for r in receitas if int(r["mes"][5:]) < mes_inicio and r["faturamento"] > 0]
        if antes:
            raise ErroEntrada(f"receita antes do início da atividade: {', '.join(antes)}")
    if mes_inicio and mes_inicio > 1:
        meses_ativos = 12 - mes_inicio + 1
        limite = (Decimal(tabela["limite_mensal_inicio_no_ano"]) * meses_ativos).quantize(CENTAVO)
        base_limite = f"proporcional: {meses_ativos} meses x {tabela['limite_mensal_inicio_no_ano']}"
    else:
        limite = Decimal(tabela["limite_anual"]).quantize(CENTAVO)
        base_limite = "anual"
    acumulado = Decimal("0.00")
    quadro, mes_excesso = [], None
    for r in receitas:
        acumulado += r["faturamento"]
        passou = acumulado > limite
        if passou and mes_excesso is None:
            mes_excesso = r["mes"]
        quadro.append({"mes": r["mes"], "faturamento": str(r["faturamento"]), "acumulado": str(acumulado),
                       "acima_do_limite": passou, "fonte": r["fonte"]})
    excesso = max(acumulado - limite, Decimal("0.00"))
    percentual = (excesso * 100 / limite).quantize(CENTAVO, ROUND_HALF_UP) if limite else Decimal("0.00")
    faixas = dados["faixas_do_excesso"]
    tolerado = Decimal(faixas["percentual_tolerado"])
    if excesso == 0:
        faixa, efeito = "dentro do limite", ""
    elif percentual <= tolerado:
        faixa, efeito = f"excesso de até {tolerado}%", faixas["ate_o_percentual"]
    else:
        faixa, efeito = f"excesso acima de {tolerado}%", faixas["acima_do_percentual"]
    ressalvas = []
    if tabela.get("estado") == "condicional":
        ressalvas.append(f"limite de {ano} condicional, usado porque a contadora confirmou a condição: {tabela.get('condicao', '')}")
    elif tabela.get("estado") != "conferido":
        ressalvas.append(f"limite de {ano} em estado {tabela.get('estado')}: conferir na fonte {tabela['fonte']}")
    meses_informados = {int(r["mes"][5:]) for r in receitas}
    primeiro = mes_inicio or 1
    ultimo = max(meses_informados) if meses_informados else 0
    faltando = [f"{ano}-{m:02d}" for m in range(primeiro, ultimo + 1) if m not in meses_informados]
    if faltando:
        ressalvas.append(f"meses sem receita informada: {', '.join(faltando)}")
    return {
        "ano": ano, "mes_inicio": mes_inicio, "limite": str(limite), "base_limite": base_limite,
        "fonte_limite": tabela["fonte"], "acumulado": str(acumulado), "excesso": str(excesso),
        "percentual_excesso": str(percentual), "mes_em_que_passou": mes_excesso, "faixa": faixa,
        "efeito_na_fonte": efeito, "fontes_faixa": faixas["fonte"], "decisao": faixas["decisao"],
        "quadro": quadro, "ressalvas": ressalvas,
    }


def brl(v: str) -> str:
    inteiro, cent = f"{Decimal(v):.2f}".split(".")
    return "R$ " + f"{int(inteiro):,}".replace(",", ".") + "," + cent


def texto(res: dict) -> str:
    l = [f"# Receita do MEI em {res['ano']}", "",
         "| Mês | Faturamento | Acumulado | Acima do limite |", "|---|---|---|---|"]
    for q in res["quadro"]:
        l.append(f"| {q['mes']} | {brl(q['faturamento'])} | {brl(q['acumulado'])} | {'sim' if q['acima_do_limite'] else 'não'} |")
    l += ["", f"- Limite ({res['base_limite']}): {brl(res['limite'])} ({res['fonte_limite']})",
          f"- Acumulado: {brl(res['acumulado'])}",
          f"- Excesso: {brl(res['excesso'])} ({res['percentual_excesso']}% do limite)",
          f"- Mês em que passou do limite: {res['mes_em_que_passou'] or 'não passou'}",
          f"- Faixa: {res['faixa']}"]
    if res["efeito_na_fonte"]:
        l.append(f"- Efeito descrito na fonte ({', '.join(res['fontes_faixa'])}): {res['efeito_na_fonte']}")
    l.append(f"- Decisão: {res['decisao']}")
    for r in res["ressalvas"]:
        l.append(f"- Ressalva: {r}")
    return "\n".join(l) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Receita do MEI e excesso sobre o limite do ano")
    ap.add_argument("receitas", help="CSV no modelo faturamento-mes-a-mes.exemplo.csv")
    ap.add_argument("--ano", type=int, required=True)
    ap.add_argument("--mes-inicio", type=int, help="mês de início da atividade, se a empresa começou no ano")
    ap.add_argument("--condicao-confirmada", action="store_true",
                    help="a contadora conferiu a condição do limite do ano (2027: LOA, LC 238/2026, art. 3º)")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    try:
        res = medir(ler_receitas(Path(args.receitas)), args.ano, args.mes_inicio,
                    condicao_confirmada=args.condicao_confirmada)
    except ErroEntrada as e:
        print(f"ERRO: {e}", file=sys.stderr)
        return 2
    print(json.dumps(res, ensure_ascii=False, indent=2) if args.json else texto(res), end="" if not args.json else "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

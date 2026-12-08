#!/usr/bin/env python3
"""Saldo do extrato x saldo contábil, conta a conta, no fechamento do mês (CON-04).

Uso:
    python3 scripts/conferir_saldos.py saldos.csv --competencia 2026-11
    python3 scripts/conferir_saldos.py saldos.csv --competencia 2026-11 --json saida.json --md saida.md

saldos.csv: o modelo `modelos/saldos-fechamento.exemplo.csv` (separado por ponto e
vírgula, linhas com # ignoradas). Colunas: conta_contabil; descricao; saldo_extrato;
saldo_contabil; explicacao. Valor no formato 1.234,56 ou -1.234,56 (saldo negativo
vale: conta garantida, cartão). saldo_extrato vazio = extrato que falta.

Resultado por conta: OK (diferença zero), DIVERGE (diferença sem explicação),
EXPLICADA (diferença com explicação escrita pela contadora ou pelo cliente) ou
FALTA_EXTRATO. O script só compara: quem decide o ajuste é a contadora. Sai 0 quando
todas as contas estão OK ou EXPLICADA, 1 quando há DIVERGE ou FALTA_EXTRATO (o
`pare_se` do CON-04) e 2 com erro de entrada.

Os saldos do extrato saem do extrato do banco (ou do `validar_movimentacoes.py` da
skill lancamentos-contabeis, que confere saldo inicial + movimentos = saldo final);
os saldos contábeis saem do balancete do Domínio. Só biblioteca padrão.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

CENTAVO = Decimal("0.01")
COLUNAS = ("conta_contabil", "descricao", "saldo_extrato", "saldo_contabil")


class ErroEntrada(ValueError):
    pass


def valor(texto: str, campo: str, linha: int) -> Decimal:
    t = str(texto).strip().replace("R$", "").replace(" ", "")
    if "," in t:
        t = t.replace(".", "").replace(",", ".")
    try:
        v = Decimal(t)
    except InvalidOperation as e:
        raise ErroEntrada(f"linha {linha}: {campo} inválido: {texto!r}") from e
    if v != v.quantize(CENTAVO):
        raise ErroEntrada(f"linha {linha}: {campo} com mais de duas casas: {texto!r}")
    return v.quantize(CENTAVO, ROUND_HALF_UP)


def brl(v: Decimal) -> str:
    sinal = "-" if v < 0 else ""
    inteiro, dec = f"{abs(v):.2f}".split(".")
    grupos = []
    while inteiro:
        grupos.insert(0, inteiro[-3:])
        inteiro = inteiro[:-3]
    return f"{sinal}R$ {'.'.join(grupos)},{dec}"


def ler_saldos(caminho: Path) -> list[dict]:
    linhas = [l for l in Path(caminho).read_text(encoding="utf-8-sig").splitlines()
              if l.strip() and not l.lstrip().startswith("#")]
    leitor = csv.DictReader(linhas, delimiter=";")
    faltam = set(COLUNAS) - set(leitor.fieldnames or [])
    if faltam:
        raise ErroEntrada(f"cabeçalho sem {', '.join(sorted(faltam))} (use o modelo saldos-fechamento.exemplo.csv)")
    saida, vistas = [], set()
    for n, r in enumerate(leitor, 2):
        conta = (r.get("conta_contabil") or "").strip()
        if not conta:
            raise ErroEntrada(f"linha {n}: conta_contabil vazia")
        if conta in vistas:
            raise ErroEntrada(f"linha {n}: conta {conta} repetida")
        vistas.add(conta)
        extrato_txt = (r.get("saldo_extrato") or "").strip()
        contabil_txt = (r.get("saldo_contabil") or "").strip()
        if not contabil_txt:
            raise ErroEntrada(f"linha {n}: saldo_contabil vazio (tire do balancete do Domínio)")
        saida.append({
            "conta_contabil": conta,
            "descricao": (r.get("descricao") or "").strip(),
            "saldo_extrato": valor(extrato_txt, "saldo_extrato", n) if extrato_txt else None,
            "saldo_contabil": valor(contabil_txt, "saldo_contabil", n),
            "explicacao": (r.get("explicacao") or "").strip(),
        })
    if not saida:
        raise ErroEntrada("arquivo sem nenhuma conta")
    return saida


def conferir(saldos: list[dict], competencia: str) -> dict:
    if not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", competencia or ""):
        raise ErroEntrada(f"competência {competencia!r} fora do formato AAAA-MM")
    contas, contagem = [], {"OK": 0, "EXPLICADA": 0, "DIVERGE": 0, "FALTA_EXTRATO": 0}
    for s in saldos:
        if s["saldo_extrato"] is None:
            situacao, dif = "FALTA_EXTRATO", None
        else:
            dif = (s["saldo_extrato"] - s["saldo_contabil"]).quantize(CENTAVO)
            if dif == 0:
                situacao = "OK"
            elif s["explicacao"]:
                situacao = "EXPLICADA"
            else:
                situacao = "DIVERGE"
        contagem[situacao] += 1
        contas.append({**s, "diferenca": dif, "situacao": situacao})
    pendentes = contagem["DIVERGE"] + contagem["FALTA_EXTRATO"]
    return {
        "competencia": competencia,
        "contas": contas,
        "contagem": contagem,
        "resultado": "PARAR" if pendentes else "SEGUIR",
        "motivo": (f"{contagem['DIVERGE']} conta(s) com diferença sem explicação e "
                   f"{contagem['FALTA_EXTRATO']} sem extrato: pare e chame a contadora")
        if pendentes else "todas as contas batem ou têm a diferença explicada",
    }


def _json(res: dict) -> dict:
    def conv(v):
        return str(v) if isinstance(v, Decimal) else v
    return {**res, "contas": [{k: conv(v) for k, v in c.items()} for c in res["contas"]]}


def em_markdown(res: dict) -> str:
    linhas = [f"# Saldos do fechamento · competência {res['competencia']}", "",
              "| Conta | Descrição | Saldo do extrato | Saldo contábil | Diferença | Situação | Explicação |",
              "|---|---|---|---|---|---|---|"]
    for c in res["contas"]:
        ext = brl(c["saldo_extrato"]) if c["saldo_extrato"] is not None else "falta extrato"
        dif = brl(c["diferenca"]) if c["diferenca"] is not None else "-"
        linhas.append(f"| {c['conta_contabil']} | {c['descricao']} | {ext} | {brl(c['saldo_contabil'])} | "
                      f"{dif} | {c['situacao']} | {c['explicacao'] or '-'} |")
    cont = res["contagem"]
    linhas += ["", f"OK: {cont['OK']} · explicadas: {cont['EXPLICADA']} · divergentes: {cont['DIVERGE']} · "
               f"sem extrato: {cont['FALTA_EXTRATO']}", "",
               f"**Resultado: {res['resultado']}** ({res['motivo']}).", "",
               "Gerado por `scripts/conferir_saldos.py`. O ajuste de qualquer diferença é decisão da contadora."]
    return "\n".join(linhas) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Saldo do extrato x saldo contábil por conta (CON-04)")
    ap.add_argument("saldos", type=Path)
    ap.add_argument("--competencia", required=True, help="AAAA-MM")
    ap.add_argument("--json", type=Path, help="grava o resultado em JSON")
    ap.add_argument("--md", type=Path, help="grava o quadro em Markdown")
    args = ap.parse_args(argv)
    try:
        res = conferir(ler_saldos(args.saldos), args.competencia)
    except (ErroEntrada, OSError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2
    md = em_markdown(res)
    if args.json:
        args.json.write_text(json.dumps(_json(res), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.md:
        args.md.write_text(md, encoding="utf-8")
    print(md, end="")
    return 0 if res["resultado"] == "SEGUIR" else 1


if __name__ == "__main__":
    sys.exit(main())

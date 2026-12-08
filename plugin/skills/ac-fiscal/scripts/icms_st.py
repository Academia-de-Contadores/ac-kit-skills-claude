#!/usr/bin/env python3
"""Conta paralela do ICMS-ST para conferir a GNRE (FIS-30).

A conta segue a LC 87/1996, art. 8º, II e § 5º (fiscal:FIS-KB-044):
  base própria  = produtos + frete + seguro e outras despesas cobradas do comprador
  ICMS próprio  = base própria x alíquota da operação
  base ST       = (base própria + IPI) x (1 + MVA)
  ICMS-ST       = base ST x alíquota interna do destino - ICMS próprio

MVA (original ou ajustada) e alíquotas NÃO vêm do script: a contadora lê na Econet
(fonte paga, só consulta) ou na legislação do estado e informa. Se o estado usa outra
regra (pauta, redução de base, MVA ajustada por fórmula própria), a conta para e a
contadora decide. O script só compara com o Total a Recolher da GNRE.

Uso:
  python3 icms_st.py --entrada conferencia.json
    {"gnre_total": "123.90", "itens": [{"ncm": "6506.10.00", "produtos": "1000.00", "frete": "50.00",
      "outras": "0", "ipi": "0", "aliquota_operacao": "0.12", "mva": "0.40", "aliquota_interna": "0.17"}]}
"""
from __future__ import annotations

import argparse
import json
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

CENTAVO = Decimal("0.01")
TOLERANCIA = Decimal("0.01")


def _dec(valor, nome: str = "valor") -> Decimal:
    if valor is None or str(valor).strip() == "":
        raise ValueError(f"{nome} vazio: a contadora informa o valor")
    if isinstance(valor, Decimal):
        return valor
    texto = str(valor).strip().replace("R$", "").replace(" ", "")
    pct = texto.endswith("%")
    texto = texto.rstrip("%")
    if "," in texto:
        texto = texto.replace(".", "").replace(",", ".")
    numero = Decimal(texto)
    return numero / 100 if pct else numero


def _taxa(valor, nome: str) -> Decimal:
    taxa = _dec(valor, nome)
    if taxa > 1:  # aceitou 17 em vez de 0,17
        raise ValueError(f"{nome} = {valor}: informe como fração (0,17) ou com % (17%)")
    if taxa < 0:
        raise ValueError(f"{nome} negativo")
    return taxa


def calcular_item(item: dict) -> dict:
    produtos = _dec(item.get("produtos"), "produtos")
    frete = _dec(item.get("frete", "0"), "frete")
    outras = _dec(item.get("outras", "0"), "outras")
    ipi = _dec(item.get("ipi", "0"), "ipi")
    aliq_op = _taxa(item.get("aliquota_operacao"), "aliquota_operacao")
    mva = _taxa(item.get("mva"), "mva")
    aliq_int = _taxa(item.get("aliquota_interna"), "aliquota_interna")
    base_propria = (produtos + frete + outras).quantize(CENTAVO, rounding=ROUND_HALF_UP)
    icms_proprio = (base_propria * aliq_op).quantize(CENTAVO, rounding=ROUND_HALF_UP)
    base_st = ((base_propria + ipi) * (1 + mva)).quantize(CENTAVO, rounding=ROUND_HALF_UP)
    icms_st = (base_st * aliq_int - icms_proprio).quantize(CENTAVO, rounding=ROUND_HALF_UP)
    if icms_st < 0:
        icms_st = Decimal("0.00")
    return {
        "ncm": item.get("ncm", ""),
        "base_propria": f"{base_propria}",
        "icms_proprio": f"{icms_proprio}",
        "base_st": f"{base_st}",
        "icms_st": f"{icms_st}",
    }


def conferir(pedido: dict) -> dict:
    itens = pedido.get("itens") or []
    if not itens:
        raise ValueError("sem itens: informe ao menos um item da nota")
    linhas = [calcular_item(i) for i in itens]
    total = sum((Decimal(l["icms_st"]) for l in linhas), Decimal("0")).quantize(CENTAVO)
    gnre = _dec(pedido.get("gnre_total"), "gnre_total").quantize(CENTAVO)
    diferenca = (gnre - total).quantize(CENTAVO)
    bate = abs(diferenca) <= TOLERANCIA
    return {
        "itens": linhas,
        "icms_st_calculado": f"{total}",
        "gnre_total": f"{gnre}",
        "diferenca": f"{diferenca}",
        "situacao": "BATE" if bate else "NAO BATE",
        "motivos_provaveis": [] if bate else [
            "MVA usada na GNRE diferente (original x ajustada 4% ou 12%)",
            "frete, seguro ou IPI fora da base em um dos lados",
            "alíquota interna ou da operação diferente da lida na Econet",
            "regra própria do estado (pauta fiscal ou redução de base): a contadora decide",
        ],
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--entrada", type=Path, required=True)
    args = ap.parse_args(argv)
    try:
        res = conferir(json.loads(args.entrada.read_text(encoding="utf-8")))
    except (ValueError, ArithmeticError) as erro:
        print(f"ERRO: {erro}", file=sys.stderr)
        return 2
    print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

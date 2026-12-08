#!/usr/bin/env python3
"""Memória de cálculo da DIRBI: valor do benefício usufruído por linha (FIS-49).

A conta é a do POP da Day: valor do benefício = tributo que seria devido sem o
benefício menos o tributo efetivamente recolhido com o benefício (exemplo do POP:
10.000,00 - 2.000,00 = 8.000,00). A lista de benefícios e os códigos da DIRBI
vêm da página oficial (fiscal:FIS-KB-064); o script não confere o código, só faz
a conta e para quando o recolhido passa do devido.

Entrada: CSV com cabeçalho
  beneficio,tributo,devido_sem_beneficio,recolhido
Saída: JSON com o valor por linha, a soma por benefício e tributo, e as paradas.

Uso:
  python3 dirbi_fruicao.py --entrada fruicao.csv --competencia 2026-11
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from pathlib import Path

CENTAVO = Decimal("0.01")
CAMPOS = ("beneficio", "tributo", "devido_sem_beneficio", "recolhido")


def _dec(valor, nome: str) -> Decimal:
    texto = str(valor or "").strip().replace("R$", "").replace(" ", "")
    if not texto:
        raise ValueError(f"{nome} vazio")
    if "," in texto:
        texto = texto.replace(".", "").replace(",", ".")
    try:
        return Decimal(texto).quantize(CENTAVO, rounding=ROUND_HALF_UP)
    except InvalidOperation as erro:
        raise ValueError(f"{nome} inválido: {valor!r}") from erro


def calcular(linhas: list[dict], competencia: str) -> dict:
    if not re.match(r"^\d{4}-\d{2}$", competencia or ""):
        raise ValueError("competência no formato AAAA-MM")
    if not linhas:
        raise ValueError("sem linhas: informe ao menos um benefício")
    faltando = [c for c in CAMPOS if c not in linhas[0]]
    if faltando:
        raise ValueError(f"faltam colunas: {', '.join(faltando)}")
    saida, pare, soma = [], [], {}
    for n, linha in enumerate(linhas, 1):
        devido = _dec(linha["devido_sem_beneficio"], f"linha {n} devido_sem_beneficio")
        recolhido = _dec(linha["recolhido"], f"linha {n} recolhido")
        valor = devido - recolhido
        if valor < 0:
            pare.append(f"linha {n}: recolhido maior que o devido sem benefício; conferir a memória de cálculo")
        chave = f"{linha['beneficio'].strip()} | {linha['tributo'].strip()}"
        soma[chave] = soma.get(chave, Decimal("0")) + valor
        saida.append({"linha": n, "beneficio": linha["beneficio"].strip(), "tributo": linha["tributo"].strip(),
                      "devido_sem_beneficio": f"{devido}", "recolhido": f"{recolhido}",
                      "valor_beneficio": f"{valor}"})
    return {"competencia": competencia, "linhas": saida,
            "por_beneficio_e_tributo": {k: f"{v}" for k, v in soma.items()},
            "total": f"{sum(soma.values(), Decimal('0'))}", "pare": pare,
            "observacao": "o código de cada benefício e o prazo de entrega são conferidos pela contadora na página da DIRBI"}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--entrada", type=Path, required=True)
    ap.add_argument("--competencia", required=True)
    args = ap.parse_args(argv)
    try:
        with args.entrada.open(encoding="utf-8", newline="") as arq:
            res = calcular(list(csv.DictReader(arq)), args.competencia)
    except (ValueError, OSError, KeyError) as erro:
        print(f"ERRO: {erro}", file=sys.stderr)
        return 2
    print(json.dumps(res, ensure_ascii=False, indent=2))
    return 1 if res["pare"] else 0


if __name__ == "__main__":
    raise SystemExit(main())

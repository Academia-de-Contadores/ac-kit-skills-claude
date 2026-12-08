#!/usr/bin/env python3
"""Confere valores lado a lado: Domínio x guia x arquivo (FIS-33, FIS-47, FIS-48 e FIS-50).

O script não calcula tributo. Ele compara o mesmo valor lido em dois ou mais
lugares (por exemplo, o ICMS apurado no Domínio, o valor da guia paga e o valor
da EFD gerada) e diz OK ou DIVERGE por linha, com a diferença em reais contra a
primeira coluna de valor (a referência). Quem decide o que fazer com a
divergência é a contadora.

Entrada: CSV com cabeçalho. A primeira coluna é o item; as demais são valores
(aceita 1.234,56, 1234.56 ou R$ 1.234,56). Célula vazia = valor não informado
(a linha fica FALTA).

Uso:
  python3 conferir_valores.py --entrada conferencia.csv [--tolerancia 0,01]
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from pathlib import Path

CENTAVO = Decimal("0.01")


def _dec(valor) -> Decimal | None:
    texto = str(valor or "").strip().replace("R$", "").replace(" ", "")
    if not texto:
        return None
    if "," in texto:
        texto = texto.replace(".", "").replace(",", ".")
    try:
        return Decimal(texto).quantize(CENTAVO, rounding=ROUND_HALF_UP)
    except InvalidOperation as erro:
        raise ValueError(f"valor inválido: {valor!r}") from erro


def conferir(linhas: list[dict], tolerancia="0.01") -> dict:
    if not linhas:
        raise ValueError("CSV sem linhas")
    colunas = list(linhas[0].keys())
    if len(colunas) < 3:
        raise ValueError("o CSV precisa do item e de pelo menos dois valores para comparar")
    item_col, ref_col, outras = colunas[0], colunas[1], colunas[2:]
    tol = _dec(tolerancia)
    saida, totais = [], {c: Decimal("0") for c in colunas[1:]}
    for linha in linhas:
        valores = {c: _dec(linha.get(c)) for c in colunas[1:]}
        for c, v in valores.items():
            if v is not None:
                totais[c] += v
        ref = valores[ref_col]
        difs = {}
        situacao = "OK"
        if ref is None or any(valores[c] is None for c in outras):
            situacao = "FALTA"
        for c in outras:
            if ref is not None and valores[c] is not None:
                dif = valores[c] - ref
                difs[c] = f"{dif}"
                if abs(dif) > tol and situacao == "OK":
                    situacao = "DIVERGE"
        saida.append({"item": linha.get(item_col, ""),
                      "valores": {c: (f"{v}" if v is not None else None) for c, v in valores.items()},
                      "diferenca_contra_" + ref_col: difs, "situacao": situacao})
    resumo = {s: sum(1 for l in saida if l["situacao"] == s) for s in ("OK", "DIVERGE", "FALTA")}
    return {"referencia": ref_col, "tolerancia": f"{tol}", "linhas": saida,
            "totais": {c: f"{v}" for c, v in totais.items()}, "resumo": resumo,
            "situacao": "BATE" if resumo["DIVERGE"] == 0 and resumo["FALTA"] == 0 else "NAO BATE"}


def ler_csv(caminho: Path) -> list[dict]:
    with Path(caminho).open(encoding="utf-8", newline="") as arq:
        return list(csv.DictReader(arq))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--entrada", type=Path, required=True)
    ap.add_argument("--tolerancia", default="0.01")
    args = ap.parse_args(argv)
    try:
        res = conferir(ler_csv(args.entrada), args.tolerancia)
    except (ValueError, OSError) as erro:
        print(f"ERRO: {erro}", file=sys.stderr)
        return 2
    print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

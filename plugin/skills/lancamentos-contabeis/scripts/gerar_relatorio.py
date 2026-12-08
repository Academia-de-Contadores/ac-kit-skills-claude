#!/usr/bin/env python3
"""Consolida as validações em um relatório Markdown auditável."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def bullets(items: list[str], empty: str) -> str:
    if not items:
        return f"- {empty}"
    return "\n".join(f"- {item}" for item in items)


def build_report(
    movement_report: dict[str, Any],
    ofx_report: dict[str, Any],
    reconciliation_report: dict[str, Any],
    *,
    reviewer: str,
) -> str:
    domain_validated = (
        ofx_report.get("compatibility_status") == "VALIDADO POR IMPORTACAO NO DOMINIO"
    )
    complete = (
        movement_report.get("status") == "CONCLUIDA"
        and ofx_report.get("structurally_valid") is True
        and reconciliation_report.get("matches") is True
        and domain_validated
    )
    status = "CONCLUIDA" if complete else "PENDENTE DE REVISAO"
    compatibility = (
        "VALIDADA POR IMPORTACAO NO DOMINIO"
        if domain_validated
        else "ESTRUTURALMENTE VALIDO - IMPORTACAO NO DOMINIO NAO VALIDADA"
        if ofx_report.get("structurally_valid")
        else "OFX INVALIDO"
    )

    return f"""# Relatorio de validacao da conciliacao

## Resumo executivo

- Status: **{status}**
- Movimentacoes: {movement_report.get("movement_count", 0)}
- Entradas: R$ {movement_report.get("total_entries", "0.00")}
- Saidas: R$ {movement_report.get("total_exits", "0.00")}
- Pendencias contabeis: {movement_report.get("pending_count", 0)}
- OFX: **{compatibility}**
- Responsavel pela revisao: {reviewer}

## Memoria de calculo

`{movement_report.get("opening_balance", "0.00")} + {movement_report.get("total_entries", "0.00")} - {movement_report.get("total_exits", "0.00")} = {movement_report.get("calculated_closing_balance", "0.00")}`

- Saldo final informado: {movement_report.get("declared_closing_balance", "0.00")}
- Diferenca: {movement_report.get("difference", "0.00")}

## Integridade das movimentacoes

### Erros
{bullets(movement_report.get("errors", []), "Nenhum erro estrutural identificado")}

### Alertas
{bullets(movement_report.get("warnings", []), "Nenhum alerta")}

## Validacao do OFX

- Estruturalmente valido: {"sim" if ofx_report.get("structurally_valid") else "nao"}
- Transacoes: {ofx_report.get("transaction_count", 0)}
- FITIDs duplicados: {len(ofx_report.get("duplicate_fitids", []))}

{bullets(ofx_report.get("errors", []), "Nenhum erro estrutural identificado")}

## Reconciliacao JSON x OFX

- Correspondencia integral: {"sim" if reconciliation_report.get("matches") else "nao"}
- Registros na origem: {reconciliation_report.get("source_count", 0)}
- Registros no OFX: {reconciliation_report.get("ofx_count", 0)}
- Ausentes no OFX: {len(reconciliation_report.get("missing_in_ofx", []))}
- Inesperados no OFX: {len(reconciliation_report.get("unexpected_in_ofx", []))}

## Limite de autonomia

A classificacao contabil permanece sugestiva ate a aprovacao do contador. O arquivo OFX reproduz o extrato bancario e nao comprova, por si so, a importacao no Dominio. A skill nao grava, transmite nem conclui lancamentos no sistema.
"""


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--movements-report", required=True, type=Path)
    parser.add_argument("--ofx-report", required=True, type=Path)
    parser.add_argument("--reconciliation-report", required=True, type=Path)
    parser.add_argument("--reviewer", required=True)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args(argv)

    report = build_report(
        json.loads(args.movements_report.read_text(encoding="utf-8")),
        json.loads(args.ofx_report.read_text(encoding="utf-8")),
        json.loads(args.reconciliation_report.read_text(encoding="utf-8")),
        reviewer=args.reviewer,
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(report, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

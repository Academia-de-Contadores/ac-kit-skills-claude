#!/usr/bin/env python3
"""Valida estruturalmente um OFX SGML destinado à importação de extrato."""

from __future__ import annotations

import argparse
import html
import json
import re
from collections import Counter
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any


TAG_PATTERN = r"<{tag}>([^<\r\n]+)"
BLOCK_PATTERN = re.compile(r"<STMTTRN>(.*?)</STMTTRN>", re.IGNORECASE | re.DOTALL)
REQUIRED_SINGLE_TAGS = {
    "BANKID",
    "BRANCHID",
    "ACCTID",
    "CURDEF",
    "DTSTART",
    "DTEND",
    "BALAMT",
    "DTASOF",
}
REQUIRED_TRANSACTION_TAGS = {"TRNTYPE", "DTPOSTED", "TRNAMT", "FITID", "MEMO"}


def extract_tag_values(text: str, tag: str) -> list[str]:
    pattern = re.compile(TAG_PATTERN.format(tag=re.escape(tag)), re.IGNORECASE)
    return [html.unescape(value.strip()) for value in pattern.findall(text)]


def first_tag(text: str, tag: str) -> str:
    values = extract_tag_values(text, tag)
    return values[0] if values else ""


def transaction_records(ofx_text: str) -> list[dict[str, str]]:
    records: list[dict[str, str]] = []
    for block in BLOCK_PATTERN.findall(ofx_text):
        record = {tag: first_tag(block, tag) for tag in REQUIRED_TRANSACTION_TAGS | {"NAME"}}
        records.append(record)
    return records


def validate_ofx_text(
    ofx_text: str,
    *,
    domain_import_validated: bool = False,
) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []

    if "OFXHEADER:100" not in ofx_text[:500]:
        errors.append("Cabecalho OFXHEADER:100 ausente")
    if "<OFX>" not in ofx_text.upper():
        errors.append("Elemento OFX ausente")

    for tag in sorted(REQUIRED_SINGLE_TAGS):
        if not extract_tag_values(ofx_text, tag):
            errors.append(f"Tag obrigatoria ausente: {tag}")

    records = transaction_records(ofx_text)
    if not records:
        errors.append("Nenhum bloco STMTTRN encontrado")

    fitids: list[str] = []
    entries = Decimal("0.00")
    exits = Decimal("0.00")
    for index, record in enumerate(records, start=1):
        for tag in sorted(REQUIRED_TRANSACTION_TAGS):
            if not record.get(tag):
                errors.append(f"Transacao {index} sem tag {tag}")
        fitid = record.get("FITID", "")
        if fitid:
            fitids.append(fitid)
        try:
            amount = Decimal(record.get("TRNAMT", "")).quantize(Decimal("0.01"))
            if amount > 0:
                entries += amount
            elif amount < 0:
                exits += abs(amount)
            else:
                errors.append(f"Transacao {index} com valor zero")
        except InvalidOperation:
            errors.append(f"Transacao {index} com TRNAMT invalido")

        posted = record.get("DTPOSTED", "")
        if posted and not re.fullmatch(r"\d{8}.*", posted):
            errors.append(f"Transacao {index} com DTPOSTED invalido")

    duplicate_fitids = sorted(
        fitid for fitid, count in Counter(fitids).items() if count > 1
    )
    if duplicate_fitids:
        errors.append("FITID duplicado: " + ", ".join(duplicate_fitids))

    start = first_tag(ofx_text, "DTSTART")[:8]
    end = first_tag(ofx_text, "DTEND")[:8]
    if start and end and start > end:
        errors.append("DTSTART posterior a DTEND")
    for index, record in enumerate(records, start=1):
        posted = record.get("DTPOSTED", "")[:8]
        if start and end and posted and not start <= posted <= end:
            errors.append(f"Transacao {index} fora do periodo OFX")

    if not domain_import_validated:
        warnings.append("Importacao real no Dominio nao comprovada")

    return {
        "structurally_valid": not errors,
        "transaction_count": len(records),
        "total_entries": f"{entries:.2f}",
        "total_exits": f"{exits:.2f}",
        "duplicate_fitids": duplicate_fitids,
        "errors": errors,
        "warnings": warnings,
        "compatibility_status": (
            "VALIDADO POR IMPORTACAO NO DOMINIO"
            if not errors and domain_import_validated
            else "ESTRUTURALMENTE VALIDO - IMPORTACAO NO DOMINIO NAO VALIDADA"
            if not errors
            else "OFX INVALIDO"
        ),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--report", type=Path)
    parser.add_argument("--domain-import-validated", action="store_true")
    args = parser.parse_args(argv)

    report = validate_ofx_text(
        args.input.read_text(encoding="utf-8"),
        domain_import_validated=args.domain_import_validated,
    )
    output = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(output, encoding="utf-8")
    else:
        print(output, end="")
    return 0 if report["structurally_valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

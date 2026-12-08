#!/usr/bin/env python3
"""Gera OFX 1.02 SGML a partir do contrato JSON validado."""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path
from typing import Any

from validar_movimentacoes import movement_key, validate_payload
from validar_ofx import validate_ofx_text


HEADER = "\n".join(
    [
        "OFXHEADER:100",
        "DATA:OFXSGML",
        "VERSION:102",
        "SECURITY:NONE",
        "ENCODING:UTF-8",
        "CHARSET:NONE",
        "COMPRESSION:NONE",
        "OLDFILEUID:NONE",
        "NEWFILEUID:NONE",
    ]
)


def clean_text(value: Any, limit: int) -> str:
    text = " ".join(str(value or "").split())
    text = "".join(char for char in text if ord(char) >= 32)
    return html.escape(text[:limit], quote=False)


def ofx_date(value: str) -> str:
    parsed = date.fromisoformat(value)
    return parsed.strftime("%Y%m%d") + "000000[-3:BRT]"


def fitid_for(metadata: dict[str, Any], movement: dict[str, Any]) -> str:
    raw = "|".join(
        [
            str(metadata.get("bank_id", "")),
            str(metadata.get("branch_id", "")),
            str(metadata.get("account_id", "")),
            *movement_key(movement),
        ]
    )
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:32].upper()


def generate_ofx(payload: dict[str, Any]) -> str:
    validation = validate_payload(payload)
    blocking_errors = [
        error
        for error in validation["errors"]
        if not error.startswith("Divergencia entre saldo calculado")
    ]
    if blocking_errors:
        raise ValueError("Movimentacoes invalidas: " + "; ".join(blocking_errors))

    metadata = payload["metadata"]
    movements = payload["movements"]
    transaction_parts: list[str] = []
    fitids: set[str] = set()
    for movement in movements:
        fitid = fitid_for(metadata, movement)
        if fitid in fitids:
            raise ValueError(f"Movimentacao duplicada gera FITID repetido: {fitid}")
        fitids.add(fitid)
        amount = Decimal(str(movement["amount"])).quantize(Decimal("0.01"))
        memo = clean_text(
            movement.get("description_normalized") or movement.get("description_original"),
            255,
        )
        name = clean_text(movement.get("description_normalized") or memo, 32)
        transaction_parts.append(
            "\n".join(
                [
                    "<STMTTRN>",
                    f"<TRNTYPE>{'CREDIT' if amount > 0 else 'DEBIT'}",
                    f"<DTPOSTED>{ofx_date(movement['date'])}",
                    f"<TRNAMT>{amount:.2f}",
                    f"<FITID>{fitid}",
                    f"<NAME>{name}",
                    f"<MEMO>{memo}",
                    "</STMTTRN>",
                ]
            )
        )

    generated_at = ofx_date(metadata["end_date"])
    body = "\n".join(
        [
            "<OFX>",
            "<SIGNONMSGSRSV1>",
            "<SONRS>",
            "<STATUS>",
            "<CODE>0",
            "<SEVERITY>INFO",
            "</STATUS>",
            f"<DTSERVER>{generated_at}",
            "<LANGUAGE>POR",
            "</SONRS>",
            "</SIGNONMSGSRSV1>",
            "<BANKMSGSRSV1>",
            "<STMTTRNRS>",
            "<TRNUID>0",
            "<STATUS>",
            "<CODE>0",
            "<SEVERITY>INFO",
            "</STATUS>",
            "<STMTRS>",
            f"<CURDEF>{clean_text(metadata.get('currency', 'BRL'), 3)}",
            "<BANKACCTFROM>",
            f"<BANKID>{clean_text(metadata['bank_id'], 20)}",
            f"<BRANCHID>{clean_text(metadata['branch_id'], 20)}",
            f"<ACCTID>{clean_text(metadata['account_id'], 40)}",
            "<ACCTTYPE>CHECKING",
            "</BANKACCTFROM>",
            "<BANKTRANLIST>",
            f"<DTSTART>{ofx_date(metadata['start_date'])}",
            f"<DTEND>{ofx_date(metadata['end_date'])}",
            *transaction_parts,
            "</BANKTRANLIST>",
            "<LEDGERBAL>",
            f"<BALAMT>{Decimal(str(metadata['closing_balance'])):.2f}",
            f"<DTASOF>{generated_at}",
            "</LEDGERBAL>",
            "</STMTRS>",
            "</STMTTRNRS>",
            "</BANKMSGSRSV1>",
            "</OFX>",
        ]
    )
    return HEADER + "\n\n" + body + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--validation-report", type=Path)
    args = parser.parse_args(argv)

    payload = json.loads(args.input.read_text(encoding="utf-8"))
    try:
        ofx = generate_ofx(payload)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    report = validate_ofx_text(
        ofx,
        domain_import_validated=bool(payload.get("metadata", {}).get("domain_import_validated")),
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(ofx, encoding="utf-8")
    if args.validation_report:
        args.validation_report.parent.mkdir(parents=True, exist_ok=True)
        args.validation_report.write_text(
            json.dumps(report, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
    return 0 if report["structurally_valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

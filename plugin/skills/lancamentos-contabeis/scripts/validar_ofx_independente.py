#!/usr/bin/env python3
"""Segunda leitura do OFX: converte folhas SGML em XML e usa ElementTree."""

from __future__ import annotations

import argparse
import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from typing import Any


LEAF_TAGS = {
    "CODE",
    "SEVERITY",
    "DTSERVER",
    "LANGUAGE",
    "TRNUID",
    "CURDEF",
    "BANKID",
    "BRANCHID",
    "ACCTID",
    "ACCTTYPE",
    "DTSTART",
    "DTEND",
    "TRNTYPE",
    "DTPOSTED",
    "TRNAMT",
    "FITID",
    "NAME",
    "MEMO",
    "BALAMT",
    "DTASOF",
}


def sgml_body_to_xml(ofx_text: str) -> str:
    start = ofx_text.upper().find("<OFX>")
    if start < 0:
        raise ValueError("Elemento OFX ausente")
    body = ofx_text[start:]
    leaf_pattern = re.compile(
        r"<(" + "|".join(sorted(LEAF_TAGS)) + r")>([^<\r\n]+)",
        re.IGNORECASE,
    )
    return leaf_pattern.sub(
        lambda match: (
            f"<{match.group(1).upper()}>{match.group(2).strip()}"
            f"</{match.group(1).upper()}>"
        ),
        body,
    )


def parse_and_validate(ofx_text: str) -> dict[str, Any]:
    errors: list[str] = []
    try:
        root = ET.fromstring(sgml_body_to_xml(ofx_text))
    except (ET.ParseError, ValueError) as exc:
        return {
            "valid": False,
            "transaction_count": 0,
            "unique_fitids": 0,
            "errors": [str(exc)],
        }

    transactions = root.findall(".//STMTTRN")
    fitids: list[str] = []
    for index, transaction in enumerate(transactions, start=1):
        for tag in ("TRNTYPE", "DTPOSTED", "TRNAMT", "FITID", "MEMO"):
            value = transaction.findtext(tag, default="").strip()
            if not value:
                errors.append(f"Transacao {index} sem {tag}")
        fitid = transaction.findtext("FITID", default="").strip()
        if fitid:
            fitids.append(fitid)

    duplicates = [fitid for fitid, count in Counter(fitids).items() if count > 1]
    if duplicates:
        errors.append("FITID duplicado: " + ", ".join(sorted(duplicates)))

    return {
        "valid": bool(transactions) and not errors,
        "transaction_count": len(transactions),
        "unique_fitids": len(set(fitids)),
        "errors": errors,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args(argv)
    report = parse_and_validate(args.input.read_text(encoding="utf-8"))
    output = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(output, encoding="utf-8")
    else:
        print(output, end="")
    return 0 if report["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

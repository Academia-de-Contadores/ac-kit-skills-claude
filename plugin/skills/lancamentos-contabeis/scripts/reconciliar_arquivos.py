#!/usr/bin/env python3
"""Compara as movimentações do JSON com os blocos STMTTRN do OFX."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from decimal import Decimal
from pathlib import Path
from typing import Any

from validar_ofx import transaction_records


def source_key(movement: dict[str, Any]) -> tuple[str, str, str]:
    description = " ".join(
        str(movement.get("description_normalized") or movement.get("description_original", "")).split()
    )
    amount = Decimal(str(movement["amount"])).quantize(Decimal("0.01"))
    return str(movement["date"]).replace("-", ""), f"{amount:.2f}", description


def ofx_key(record: dict[str, str]) -> tuple[str, str, str]:
    amount = Decimal(record["TRNAMT"]).quantize(Decimal("0.01"))
    return record["DTPOSTED"][:8], f"{amount:.2f}", record["MEMO"]


def display_key(key: tuple[str, str, str]) -> str:
    return " | ".join(key)


def reconcile(payload: dict[str, Any], ofx_text: str) -> dict[str, Any]:
    source = Counter(source_key(movement) for movement in payload.get("movements", []))
    target = Counter(ofx_key(record) for record in transaction_records(ofx_text))
    missing = list((source - target).elements())
    unexpected = list((target - source).elements())
    return {
        "matches": not missing and not unexpected,
        "source_count": sum(source.values()),
        "ofx_count": sum(target.values()),
        "missing_in_ofx": [display_key(key) for key in missing],
        "unexpected_in_ofx": [display_key(key) for key in unexpected],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--ofx", required=True, type=Path)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args(argv)

    payload = json.loads(args.input.read_text(encoding="utf-8"))
    report = reconcile(payload, args.ofx.read_text(encoding="utf-8"))
    output = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(output, encoding="utf-8")
    else:
        print(output, end="")
    return 0 if report["matches"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

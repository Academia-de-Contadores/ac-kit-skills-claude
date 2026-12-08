#!/usr/bin/env python3
"""Sugere contas somente por correspondências explícitas do plano fornecido."""

from __future__ import annotations

import argparse
import csv
import json
import unicodedata
from pathlib import Path
from typing import Any


def normalize(value: Any) -> str:
    text = unicodedata.normalize("NFKD", str(value))
    ascii_text = "".join(char for char in text if not unicodedata.combining(char))
    return " ".join(ascii_text.upper().split())


def load_accounts(path: Path) -> list[dict[str, Any]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    accounts: list[dict[str, Any]] = []
    for row in rows:
        aliases = [item.strip() for item in str(row.get("aliases", "")).split("|") if item.strip()]
        accounts.append(
            {
                "code": str(row.get("codigo", "")).strip(),
                "name": str(row.get("nome", "")).strip(),
                "type": normalize(row.get("tipo", "")),
                "aliases": sorted(
                    {normalize(row.get("nome", "")), *(normalize(alias) for alias in aliases)},
                    key=len,
                    reverse=True,
                ),
            }
        )
    return accounts


def classify_movement(
    movement: dict[str, Any],
    accounts: list[dict[str, Any]],
    *,
    allow_advance_accounts: bool = False,
) -> dict[str, Any]:
    result = dict(movement)
    description = normalize(
        movement.get("description_normalized") or movement.get("description_original", "")
    )
    candidates: list[tuple[int, dict[str, Any], str]] = []
    for account in accounts:
        if account["type"] == "ADIANTAMENTO" and not allow_advance_accounts:
            continue
        for alias in account["aliases"]:
            if alias and alias in description:
                candidates.append((len(alias), account, alias))
                break

    candidates.sort(key=lambda item: item[0], reverse=True)
    if candidates:
        _, account, alias = candidates[0]
        result.update(
            {
                "account_code": account["code"],
                "account_name": account["name"],
                "justification": f"Correspondencia explicita no plano: {alias}",
                "confidence": "alto",
                "status": "conciliado",
                "pending_reason": "",
            }
        )
        return result

    result.update(
        {
            "account_code": "",
            "account_name": "",
            "justification": "",
            "confidence": "baixo",
            "status": "pendente",
            "pending_reason": "Pessoa ou historico nao localizado no plano de contas",
        }
    )
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--plan", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--allow-advance-accounts", action="store_true")
    args = parser.parse_args(argv)

    payload = json.loads(args.input.read_text(encoding="utf-8"))
    accounts = load_accounts(args.plan)
    payload["movements"] = [
        classify_movement(
            movement,
            accounts,
            allow_advance_accounts=args.allow_advance_accounts,
        )
        for movement in payload.get("movements", [])
    ]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

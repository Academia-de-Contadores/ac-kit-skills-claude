#!/usr/bin/env python3
"""Valida o contrato JSON de movimentações antes de gerar XLSX ou OFX."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any


MONEY = Decimal("0.01")
REQUIRED_METADATA = {
    "bank_id",
    "branch_id",
    "account_id",
    "currency",
    "start_date",
    "end_date",
    "opening_balance",
    "closing_balance",
}
REQUIRED_MOVEMENT = {
    "source_page",
    "date",
    "description_original",
    "description_normalized",
    "amount",
    "nature",
}


def money(value: Any) -> Decimal:
    try:
        return Decimal(str(value)).quantize(MONEY)
    except (InvalidOperation, TypeError, ValueError) as exc:
        raise ValueError(f"Valor monetario invalido: {value!r}") from exc


def money_text(value: Decimal) -> str:
    return f"{value.quantize(MONEY):.2f}"


def iso_date(value: Any, field: str) -> date:
    try:
        return date.fromisoformat(str(value))
    except ValueError as exc:
        raise ValueError(f"{field} deve usar AAAA-MM-DD: {value!r}") from exc


def movement_key(movement: dict[str, Any]) -> tuple[str, str, str, str]:
    description = " ".join(str(movement.get("description_normalized", "")).split()).upper()
    document = str(movement.get("document", "")).strip().upper()
    try:
        amount = money_text(money(movement.get("amount")))
    except ValueError:
        amount = str(movement.get("amount"))
    return str(movement.get("date")), amount, description, document


def validate_payload(payload: dict[str, Any]) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    metadata = payload.get("metadata")
    movements = payload.get("movements")

    if not isinstance(metadata, dict):
        metadata = {}
        errors.append("Campo metadata ausente ou invalido")
    if not isinstance(movements, list):
        movements = []
        errors.append("Campo movements ausente ou invalido")

    missing_metadata = sorted(REQUIRED_METADATA - set(metadata))
    if missing_metadata:
        errors.append("Metadados obrigatorios ausentes: " + ", ".join(missing_metadata))

    try:
        start = iso_date(metadata.get("start_date"), "start_date")
        end = iso_date(metadata.get("end_date"), "end_date")
        if start > end:
            errors.append("start_date posterior a end_date")
    except ValueError as exc:
        errors.append(str(exc))
        start = end = None

    try:
        opening = money(metadata.get("opening_balance"))
    except ValueError as exc:
        errors.append(str(exc))
        opening = Decimal("0.00")
    try:
        declared_closing = money(metadata.get("closing_balance"))
    except ValueError as exc:
        errors.append(str(exc))
        declared_closing = Decimal("0.00")

    entries = Decimal("0.00")
    exits = Decimal("0.00")
    pages_seen: set[int] = set()
    keys: list[tuple[str, str, str, str]] = []
    pending_count = 0

    for index, movement in enumerate(movements, start=1):
        if not isinstance(movement, dict):
            errors.append(f"Movimentacao {index} nao e um objeto")
            continue
        missing = sorted(REQUIRED_MOVEMENT - set(movement))
        if missing:
            errors.append(
                f"Movimentacao {index} com campos obrigatorios ausentes: {', '.join(missing)}"
            )
            continue

        try:
            movement_date = iso_date(movement["date"], f"movements[{index}].date")
            if start and end and not start <= movement_date <= end:
                errors.append(f"Movimentacao {index} fora do periodo: {movement['date']}")
        except ValueError as exc:
            errors.append(str(exc))

        try:
            page = int(movement["source_page"])
            if page < 1:
                raise ValueError
            pages_seen.add(page)
        except (TypeError, ValueError):
            errors.append(f"Movimentacao {index} com pagina de origem invalida")

        try:
            amount = money(movement["amount"])
            nature = str(movement["nature"]).lower()
            if amount > 0:
                entries += amount
                if nature != "entrada":
                    errors.append(f"Movimentacao {index}: valor positivo deve ser entrada")
            elif amount < 0:
                exits += abs(amount)
                if nature != "saida":
                    errors.append(f"Movimentacao {index}: valor negativo deve ser saida")
            else:
                errors.append(f"Movimentacao {index}: valor zero nao permitido")
        except ValueError as exc:
            errors.append(str(exc))

        if not str(movement.get("description_original", "")).strip():
            errors.append(f"Movimentacao {index} sem descricao original")
        if "\n" in str(movement.get("description_normalized", "")):
            errors.append(f"Movimentacao {index} com quebra de linha na descricao normalizada")

        status = str(movement.get("status", "")).lower()
        if status != "conciliado":
            pending_count += 1
        if status == "conciliado" and not str(movement.get("account_code", "")).strip():
            errors.append(f"Movimentacao {index} conciliada sem codigo de conta")

        keys.append(movement_key(movement))

    duplicate_keys = [key for key, count in Counter(keys).items() if count > 1]
    for duplicate in duplicate_keys:
        errors.append(
            "Movimentacao duplicada: "
            + " | ".join(duplicate)
        )

    expected_pages = {int(page) for page in metadata.get("expected_pdf_pages", [])}
    missing_pages = sorted(expected_pages - pages_seen)
    if missing_pages:
        errors.append(
            "Pagina(s) do extrato sem movimentacoes extraidas: "
            + ", ".join(map(str, missing_pages))
        )

    calculated = opening + entries - exits
    difference = calculated - declared_closing
    if difference != Decimal("0.00"):
        errors.append(f"Divergencia entre saldo calculado e saldo informado: {money_text(difference)}")

    if not metadata.get("domain_import_validated", False):
        warnings.append("Importacao no Dominio ainda nao validada")
    if not metadata.get("human_review_approved", False):
        warnings.append("Revisao humana ainda nao aprovada")
    if pending_count:
        warnings.append(f"{pending_count} movimentacao(oes) pendente(s) de classificacao")

    complete = (
        not errors
        and pending_count == 0
        and bool(metadata.get("domain_import_validated", False))
        and bool(metadata.get("human_review_approved", False))
    )

    return {
        "movement_count": len(movements),
        "total_entries": money_text(entries),
        "total_exits": money_text(exits),
        "opening_balance": money_text(opening),
        "declared_closing_balance": money_text(declared_closing),
        "calculated_closing_balance": money_text(calculated),
        "difference": money_text(difference),
        "pages_seen": sorted(pages_seen),
        "pending_count": pending_count,
        "errors": errors,
        "warnings": warnings,
        "status": "CONCLUIDA" if complete else "PENDENTE DE REVISAO",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args(argv)

    payload = json.loads(args.input.read_text(encoding="utf-8"))
    report = validate_payload(payload)
    output = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(output, encoding="utf-8")
    else:
        print(output, end="")
    return 1 if report["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())

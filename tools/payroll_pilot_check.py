#!/usr/bin/env python3
"""Review a private OGC payroll pilot CSV without creating payments.

The CSV should live under .ogcoin-payroll/ or another private, gitignored
location. This script checks public account/trustline status and operational
approval fields. It never signs transactions, submits XDR, or reads secret keys.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

try:
    from stellar_sdk import StrKey
except Exception:  # pragma: no cover - optional dependency fallback
    StrKey = None


ASSET_CODE = "OGC"
ISSUER = "GDSIFZE6L35WW2VMI2GDEA44HO34QNAAXTC473ZQDQZEUM2HGCC6GY57"
HORIZON_URL = "https://horizon.stellar.org"
PUBLIC_ACCOUNT_RE = re.compile(r"^G[A-Z2-7]{55}$")
EXPECTED_COLUMNS = [
    "recipient_id",
    "worker_relationship",
    "country",
    "public_address",
    "payment_kind",
    "ogc_amount",
    "usd_value_basis",
    "fiat_compensation_preserved",
    "written_consent",
    "tax_form_status",
    "local_law_review_status",
    "sanctions_screening_status",
    "trustline_status",
    "notes",
]

RELATIONSHIPS = {"employee", "contractor", "grantee", "volunteer"}
PAYMENT_KINDS = {"supplemental_award", "contractor_bonus", "grant", "test_distribution"}
TRUTHY = {"yes", "y", "true", "1", "confirmed", "complete", "completed"}
TAX_FORM_OK = {"collected", "not_applicable", "counsel_approved"}
LOCAL_LAW_OK = {"approved", "not_applicable", "counsel_approved"}
SANCTIONS_OK = {"clear", "cleared"}


def normalize(value: str) -> str:
    return (value or "").strip().lower()


def mask_address(address: str) -> str:
    if len(address) < 16:
        return address
    return f"{address[:8]}...{address[-6:]}"


def valid_public_key(address: str) -> bool:
    if not PUBLIC_ACCOUNT_RE.fullmatch(address):
        return False
    if StrKey:
        return StrKey.is_valid_ed25519_public_key(address)
    return True


def http_json(url: str) -> tuple[dict[str, Any] | None, str | None]:
    try:
        request = Request(url, headers={"Accept": "application/json", "User-Agent": "OGCoin-Payroll-Pilot/0.1"})
        with urlopen(request, timeout=15) as response:
            return json.loads(response.read().decode("utf-8")), None
    except HTTPError as exc:
        return None, f"HTTP {exc.code}: {exc.reason}"
    except (URLError, TimeoutError, ValueError) as exc:
        return None, str(exc)


def account_status(address: str, offline: bool) -> dict[str, Any]:
    if not address:
        return {"exists": False, "has_trustline": False, "funded": False, "balance": "0", "error": "missing address"}
    if address.startswith("S"):
        return {
            "exists": False,
            "has_trustline": False,
            "funded": False,
            "balance": "0",
            "error": "secret seed entered; remove it immediately",
        }
    if not valid_public_key(address):
        return {"exists": False, "has_trustline": False, "funded": False, "balance": "0", "error": "invalid public address"}
    if offline:
        return {"exists": None, "has_trustline": None, "funded": None, "balance": "unknown", "error": None}

    data, error = http_json(f"{HORIZON_URL}/accounts/{address}")
    if error:
        return {"exists": False, "has_trustline": False, "funded": False, "balance": "0", "error": error}

    for item in data.get("balances", []):
        if item.get("asset_code") == ASSET_CODE and item.get("asset_issuer") == ISSUER:
            balance = item.get("balance", "0")
            return {
                "exists": True,
                "has_trustline": True,
                "funded": balance not in {"0", "0.0", "0.0000000"},
                "balance": balance,
                "error": None,
            }
    return {"exists": True, "has_trustline": False, "funded": False, "balance": "0", "error": None}


def parse_amount(value: str) -> Decimal | None:
    try:
        amount = Decimal((value or "").strip())
    except (InvalidOperation, ValueError):
        return None
    if amount <= 0:
        return None
    return amount


def load_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = [column for column in EXPECTED_COLUMNS if column not in (reader.fieldnames or [])]
        if missing:
            raise ValueError(f"missing expected column(s): {', '.join(missing)}")
        return [{key: (row.get(key) or "").strip() for key in EXPECTED_COLUMNS} for row in reader]


def row_blockers(row: dict[str, str], status: dict[str, Any], max_amount: Decimal, offline: bool) -> list[str]:
    blockers: list[str] = []
    relationship = normalize(row["worker_relationship"])
    payment_kind = normalize(row["payment_kind"])
    amount = parse_amount(row["ogc_amount"])

    if relationship not in RELATIONSHIPS:
        blockers.append(f"worker_relationship must be one of {', '.join(sorted(RELATIONSHIPS))}")
    if payment_kind not in PAYMENT_KINDS:
        blockers.append(f"payment_kind must be one of {', '.join(sorted(PAYMENT_KINDS))}")
    if not row["country"].strip():
        blockers.append("country is required")
    if amount is None:
        blockers.append("ogc_amount must be positive")
    elif amount > max_amount:
        blockers.append(f"ogc_amount exceeds pilot cap {max_amount}")
    if not row["usd_value_basis"].strip():
        blockers.append("usd_value_basis is required")
    if normalize(row["fiat_compensation_preserved"]) not in TRUTHY:
        blockers.append("fiat_compensation_preserved must be yes")
    if normalize(row["written_consent"]) not in TRUTHY:
        blockers.append("written_consent must be yes")
    if normalize(row["tax_form_status"]) not in TAX_FORM_OK:
        blockers.append(f"tax_form_status must be one of {', '.join(sorted(TAX_FORM_OK))}")
    if normalize(row["local_law_review_status"]) not in LOCAL_LAW_OK:
        blockers.append(f"local_law_review_status must be one of {', '.join(sorted(LOCAL_LAW_OK))}")
    if normalize(row["sanctions_screening_status"]) not in SANCTIONS_OK:
        blockers.append(f"sanctions_screening_status must be one of {', '.join(sorted(SANCTIONS_OK))}")
    if relationship == "employee" and payment_kind != "supplemental_award":
        blockers.append("employee rows must use payment_kind=supplemental_award")

    if status["error"]:
        blockers.append(status["error"])
    if not offline and not status["exists"]:
        blockers.append("account not found")
    if not offline and not status["has_trustline"]:
        blockers.append("OGC trustline not found")

    return blockers


def command_check(args: argparse.Namespace) -> int:
    rows = load_rows(args.csv_path)
    max_amount = Decimal(args.max_amount)
    summary = {
        "rows": len(rows),
        "ready": 0,
        "blocked": 0,
        "accounts_found": 0,
        "trustlines_found": 0,
        "funded_holders": 0,
        "secret_seed_errors": 0,
    }

    print(f"Payroll pilot file: {args.csv_path}")
    print(f"Asset: {ASSET_CODE}:{ISSUER}")
    print("Mode: review only; no XDR is created and no payment is submitted.")
    print("")

    for row in rows:
        status = account_status(row["public_address"], args.offline)
        blockers = row_blockers(row, status, max_amount, args.offline)
        ready = not blockers
        if ready:
            summary["ready"] += 1
        else:
            summary["blocked"] += 1
        if status["exists"]:
            summary["accounts_found"] += 1
        if status["has_trustline"]:
            summary["trustlines_found"] += 1
        if status["funded"]:
            summary["funded_holders"] += 1
        if "secret seed" in (status["error"] or ""):
            summary["secret_seed_errors"] += 1

        address = row["public_address"] if args.show_addresses else mask_address(row["public_address"])
        print(
            f"{row['recipient_id'] or 'unlabeled':<16} "
            f"{normalize(row['worker_relationship']) or 'blank':<10} "
            f"{row['country'] or 'blank':<14} "
            f"{address:<24} "
            f"amount={row['ogc_amount'] or 'blank':<10} "
            f"trustline={str(status['has_trustline']).lower():<5} "
            f"ready={str(ready).lower()}"
        )
        if blockers:
            print(f"  blockers: {'; '.join(blockers)}")

    print("")
    print("Summary:")
    for key, value in summary.items():
        print(f"- {key}: {value}")

    if summary["secret_seed_errors"]:
        print("")
        print("Remove any S... secret immediately and rotate the affected wallet if it was exposed.")
    if summary["blocked"]:
        return 2
    return 0


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Check a private OGC payroll pilot recipient CSV.")
    parser.add_argument("csv_path", type=Path, help="Path to private payroll pilot CSV.")
    parser.add_argument("--max-amount", default="100", help="Per-recipient OGC pilot cap. Default: 100.")
    parser.add_argument("--offline", action="store_true", help="Skip Horizon account and trustline checks.")
    parser.add_argument("--show-addresses", action="store_true", help="Print full public addresses instead of masked addresses.")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    try:
        Decimal(args.max_amount)
    except InvalidOperation:
        print("ERROR: --max-amount must be a decimal number", file=sys.stderr)
        return 1
    try:
        return command_check(args)
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

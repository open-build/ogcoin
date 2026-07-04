#!/usr/bin/env python3
"""Check private trustline campaign CSV status without writing recipient data.

The input CSV is expected to live under .ogcoin-campaigns/ or another private,
gitignored location. The script prints aggregate counts and masks addresses by
default. It never signs transactions, submits XDR, or reads secret keys.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

try:
    from stellar_sdk import StrKey
except Exception:  # pragma: no cover - optional dependency fallback
    StrKey = None


PROJECT_ROOT = Path(__file__).resolve().parents[1]
ASSET_CODE = "OGC"
ISSUER = "GDSIFZE6L35WW2VMI2GDEA44HO34QNAAXTC473ZQDQZEUM2HGCC6GY57"
HORIZON_URL = "https://horizon.stellar.org"
PUBLIC_ACCOUNT_RE = re.compile(r"^G[A-Z2-7]{55}$")
EXPECTED_COLUMNS = [
    "tester_id",
    "contact_name",
    "contact_method",
    "public_address",
    "consent_status",
    "invited_at",
    "trustline_status",
    "funded_status",
    "notes",
]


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
        request = Request(url, headers={"Accept": "application/json", "User-Agent": "OGCoin-Trustline-Campaign/0.1"})
        with urlopen(request, timeout=15) as response:
            return json.loads(response.read().decode("utf-8")), None
    except HTTPError as exc:
        return None, f"HTTP {exc.code}: {exc.reason}"
    except (URLError, TimeoutError, ValueError) as exc:
        return None, str(exc)


def account_status(address: str) -> dict[str, Any]:
    if not address:
        return {"exists": False, "has_trustline": False, "funded": False, "balance": "0", "error": "missing address"}
    if address.startswith("S"):
        return {"exists": False, "has_trustline": False, "funded": False, "balance": "0", "error": "secret seed entered; remove it immediately"}
    if not valid_public_key(address):
        return {"exists": False, "has_trustline": False, "funded": False, "balance": "0", "error": "invalid public address"}

    data, error = http_json(f"{HORIZON_URL}/accounts/{address}")
    if error:
        return {"exists": False, "has_trustline": False, "funded": False, "balance": "0", "error": error}

    balance = "0"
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


def load_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = [column for column in EXPECTED_COLUMNS if column not in (reader.fieldnames or [])]
        if missing:
            raise ValueError(f"missing expected column(s): {', '.join(missing)}")
        return [{key: (row.get(key) or "").strip() for key in EXPECTED_COLUMNS} for row in reader]


def command_check(args: argparse.Namespace) -> int:
    rows = load_rows(args.csv_path)
    summary = {
        "rows": len(rows),
        "opted_in": 0,
        "valid_public_addresses": 0,
        "accounts_found": 0,
        "trustlines_found": 0,
        "funded_holders": 0,
        "errors": 0,
    }

    print(f"Campaign file: {args.csv_path}")
    print(f"Asset: {ASSET_CODE}:{ISSUER}")
    print("")

    for row in rows:
        consent = row["consent_status"] or "blank"
        address = row["public_address"]
        if consent == "opted_in":
            summary["opted_in"] += 1
        if valid_public_key(address):
            summary["valid_public_addresses"] += 1

        status = account_status(address)
        if status["exists"]:
            summary["accounts_found"] += 1
        if status["has_trustline"]:
            summary["trustlines_found"] += 1
        if status["funded"]:
            summary["funded_holders"] += 1
        if status["error"]:
            summary["errors"] += 1

        display_address = address if args.show_addresses else mask_address(address)
        print(
            f"{row['tester_id'] or 'unlabeled':<14} "
            f"{consent:<14} "
            f"{display_address:<24} "
            f"exists={str(status['exists']).lower():<5} "
            f"trustline={str(status['has_trustline']).lower():<5} "
            f"funded={str(status['funded']).lower():<5} "
            f"balance={status['balance']}"
            + (f" error={status['error']}" if status["error"] else "")
        )

    print("")
    print("Summary:")
    for key, value in summary.items():
        print(f"- {key}: {value}")

    if summary["errors"]:
        return 2
    return 0


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Check a private OGC trustline campaign tracker CSV.")
    parser.add_argument("csv_path", type=Path, help="Path to private campaign CSV.")
    parser.add_argument("--show-addresses", action="store_true", help="Print full public addresses instead of masked addresses.")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    try:
        return command_check(args)
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Generate non-custodial OGC checkout links for CollabHub marketplace requests.

This tool validates public payment request data and writes checkout URLs. It
never signs transactions, submits XDR, reads secret keys, or contacts CollabHub.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

try:
    from stellar_sdk import StrKey
except Exception:  # pragma: no cover - optional dependency fallback
    StrKey = None

from impact_policy import DEFAULT_POLICY_PATH, ImpactPolicyError, calculate_split, load_policy


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CHECKOUT_URL = "https://www.opengreencoin.com/checkout.html"
DEFAULT_OUTPUT_DIR = PROJECT_ROOT / ".ogcoin-collabhub"
HORIZON_URL = "https://horizon.stellar.org"
PUBLIC_ACCOUNT_RE = re.compile(r"^G[A-Z2-7]{55}$")
REFERENCE_RE = re.compile(r"^[A-Za-z0-9._-]{1,20}$")
EXPECTED_COLUMNS = [
    "request_id",
    "listing_id",
    "recipient_public_address",
    "gross_amount_ogc",
    "reference",
    "flow_type",
    "approval_status",
    "refund_terms_url",
    "notes",
]


class CollabHubPaymentError(ImpactPolicyError):
    """Raised when a CollabHub payment request cannot be prepared."""


def valid_public_key(address: str) -> bool:
    if not PUBLIC_ACCOUNT_RE.fullmatch(address):
        return False
    if StrKey:
        return StrKey.is_valid_ed25519_public_key(address)
    return True


def safe_reference(*parts: str) -> str:
    raw = "-".join(part.strip() for part in parts if part and part.strip()) or "collabhub"
    clean = re.sub(r"[^A-Za-z0-9._-]+", "-", raw).strip("-._") or "collabhub"
    if REFERENCE_RE.fullmatch(clean):
        return clean
    digest = hashlib.sha256(raw.encode("utf-8")).hexdigest()[:8]
    stem = clean[:11].strip("-._") or "collabhub"
    return f"{stem}-{digest}"[:20]


def http_json(url: str) -> tuple[dict[str, Any] | None, str | None]:
    try:
        request = Request(url, headers={"Accept": "application/json", "User-Agent": "OGCoin-CollabHub-Link/0.1"})
        with urlopen(request, timeout=15) as response:
            return json.loads(response.read().decode("utf-8")), None
    except HTTPError as exc:
        return None, f"HTTP {exc.code}: {exc.reason}"
    except (URLError, TimeoutError, ValueError) as exc:
        return None, str(exc)


def find_ogc_balance(account: dict[str, Any], issuer: str) -> dict[str, Any] | None:
    for balance in account.get("balances", []):
        if balance.get("asset_code") == "OGC" and balance.get("asset_issuer") == issuer:
            return balance
    return None


def check_trustline(address: str, issuer: str) -> tuple[bool, str | None]:
    data, error = http_json(f"{HORIZON_URL}/accounts/{address}")
    if error:
        return False, error
    balance = find_ogc_balance(data or {}, issuer)
    if balance is None:
        return False, "OGC trustline not found"
    if not balance.get("is_authorized", True):
        return False, "OGC trustline is not authorized"
    return True, None


def build_checkout_url(base_url: str, recipient: str, gross_amount: str, flow_type: str, reference: str) -> str:
    query = urlencode(
        {
            "recipient": recipient,
            "amount": gross_amount,
            "flow": flow_type,
            "reference": reference,
        }
    )
    separator = "&" if "?" in base_url else "?"
    return f"{base_url}{separator}{query}"


def normalize_row(row: dict[str, str], args: argparse.Namespace) -> dict[str, str]:
    return {
        "request_id": (row.get("request_id") or args.request_id or "").strip(),
        "listing_id": (row.get("listing_id") or args.listing_id or "").strip(),
        "recipient_public_address": (row.get("recipient_public_address") or args.recipient or "").strip(),
        "gross_amount_ogc": (row.get("gross_amount_ogc") or args.gross_amount or "").strip(),
        "reference": (row.get("reference") or args.reference or "").strip(),
        "flow_type": (row.get("flow_type") or args.flow_type or "official_marketplace").strip(),
        "approval_status": (row.get("approval_status") or args.approval_status or "approved").strip(),
        "refund_terms_url": (row.get("refund_terms_url") or "").strip(),
        "notes": (row.get("notes") or "").strip(),
    }


def validate_request(row: dict[str, str], policy: dict[str, Any], args: argparse.Namespace) -> dict[str, Any]:
    blockers: list[str] = []
    warnings: list[str] = []
    issuer = policy["asset"]["issuer"]
    included_flows = set(policy["included_flows"])
    excluded_flows = set(policy["excluded_flows"])
    flow_type = row["flow_type"] or "official_marketplace"
    reference = row["reference"] or safe_reference(row["request_id"], row["listing_id"])

    if not row["request_id"]:
        warnings.append("request_id is blank; keep a private CollabHub order mapping")
    if not row["listing_id"]:
        warnings.append("listing_id is blank")
    if row["approval_status"].lower() != "approved":
        blockers.append("approval_status must be approved before generating a payer-facing link")
    if flow_type in excluded_flows:
        blockers.append(f"{flow_type} is explicitly excluded from impact checkout")
    if flow_type not in included_flows:
        blockers.append(f"{flow_type} is not an included impact-policy flow")
    if flow_type == "payroll":
        blockers.append("payroll must use the payroll pilot workflow, not marketplace checkout")
    if not valid_public_key(row["recipient_public_address"]):
        blockers.append("recipient_public_address must be a valid Stellar G... account")
    if row["recipient_public_address"] == issuer:
        blockers.append("issuer cannot be a marketplace payment recipient")
    if row["recipient_public_address"] == policy["routing"]["treasury"]:
        blockers.append("impact treasury cannot be a marketplace payment recipient")

    try:
        split = calculate_split(row["gross_amount_ogc"], policy)
    except ImpactPolicyError as exc:
        split = {
            "gross_amount": row["gross_amount_ogc"],
            "recipient_amount": "",
            "contribution_amount": "",
        }
        blockers.append(str(exc))

    if not REFERENCE_RE.fullmatch(reference):
        generated = safe_reference(reference, row["request_id"], row["listing_id"])
        warnings.append(f"reference normalized to {generated}")
        reference = generated

    if args.online and valid_public_key(row["recipient_public_address"]):
        ok, error = check_trustline(row["recipient_public_address"], issuer)
        if not ok:
            blockers.append(f"recipient trustline check failed: {error}")
        treasury_ok, treasury_error = check_trustline(policy["routing"]["treasury"], issuer)
        if not treasury_ok:
            blockers.append(f"impact treasury trustline check failed: {treasury_error}")

    checkout_url = ""
    if not blockers:
        checkout_url = build_checkout_url(
            args.checkout_url,
            row["recipient_public_address"],
            split["gross_amount"],
            flow_type,
            reference,
        )

    return {
        "request_id": row["request_id"],
        "listing_id": row["listing_id"],
        "recipient_public_address": row["recipient_public_address"],
        "gross_amount_ogc": split["gross_amount"],
        "recipient_amount_ogc": split["recipient_amount"],
        "impact_contribution_ogc": split["contribution_amount"],
        "flow_type": flow_type,
        "reference": reference,
        "checkout_url": checkout_url,
        "status": "ready" if not blockers else "blocked",
        "blockers": "; ".join(blockers),
        "warnings": "; ".join(warnings),
    }


def load_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = [column for column in EXPECTED_COLUMNS if column not in (reader.fieldnames or [])]
        if missing:
            raise CollabHubPaymentError(f"missing expected column(s): {', '.join(missing)}")
        return [{key: (row.get(key) or "").strip() for key in EXPECTED_COLUMNS} for row in reader]


def write_output(rows: list[dict[str, Any]], output: Path) -> None:
    output.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    fields = [
        "request_id",
        "listing_id",
        "recipient_public_address",
        "gross_amount_ogc",
        "recipient_amount_ogc",
        "impact_contribution_ogc",
        "flow_type",
        "reference",
        "checkout_url",
        "status",
        "blockers",
        "warnings",
    ]
    with output.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    output.chmod(0o600)


def command_generate(args: argparse.Namespace) -> int:
    policy = load_policy(Path(args.policy))
    if args.csv_path:
        raw_rows = load_csv(args.csv_path)
    else:
        raw_rows = [{}]

    rows = [validate_request(normalize_row(row, args), policy, args) for row in raw_rows]
    ready = sum(1 for row in rows if row["status"] == "ready")
    blocked = len(rows) - ready

    if args.output:
        write_output(rows, args.output)
        print(f"Wrote: {args.output}")
    else:
        for row in rows:
            print(f"{row['request_id'] or 'single'} {row['status']} {row['reference']}")
            if row["checkout_url"]:
                print(row["checkout_url"])
            if row["blockers"]:
                print(f"blockers: {row['blockers']}")
            if row["warnings"]:
                print(f"warnings: {row['warnings']}")

    print("")
    print(f"Summary: {ready} ready, {blocked} blocked")
    return 2 if blocked else 0


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate OGC checkout links for CollabHub marketplace requests.")
    parser.add_argument("--csv", dest="csv_path", type=Path, help="Private CollabHub payment request CSV.")
    parser.add_argument("--output", type=Path, help="Private output CSV for generated payment links.")
    parser.add_argument("--request-id", help="CollabHub order/request id for a single link.")
    parser.add_argument("--listing-id", help="CollabHub listing id for a single link.")
    parser.add_argument("--recipient", help="Recipient public Stellar G... account for a single link.")
    parser.add_argument("--gross-amount", help="Gross OGC amount for a single link.")
    parser.add_argument("--reference", help="Public-safe Stellar memo reference. Auto-generated if omitted.")
    parser.add_argument("--flow-type", default="official_marketplace", help="Impact policy flow type.")
    parser.add_argument("--approval-status", default="approved", help="Single-link approval status. Default: approved.")
    parser.add_argument("--checkout-url", default=DEFAULT_CHECKOUT_URL, help="Base OGC checkout URL.")
    parser.add_argument("--policy", default=str(DEFAULT_POLICY_PATH), help="Impact policy JSON path.")
    parser.add_argument("--online", action="store_true", help="Check recipient and treasury trustlines against Horizon.")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    if not args.csv_path and not (args.recipient and args.gross_amount):
        print("ERROR: provide --csv or both --recipient and --gross-amount", file=sys.stderr)
        return 1
    try:
        return command_generate(args)
    except (OSError, ImpactPolicyError, CollabHubPaymentError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Create a guarded OGC trustline on Stellar Mainnet.

The wallet secret is read only from an environment variable and is never
printed or written. The tool does nothing without --submit.
"""

from __future__ import annotations

import argparse
import os
import sys
from decimal import Decimal, InvalidOperation

from stellar_sdk import Asset, Keypair, Network, Server, StrKey, TransactionBuilder
from stellar_sdk.exceptions import NotFoundError


HORIZON = "https://horizon.stellar.org"
ASSET_CODE = "OGC"
ISSUER = "GDSIFZE6L35WW2VMI2GDEA44HO34QNAAXTC473ZQDQZEUM2HGCC6GY57"
SECRET_ENV = "OGC_TRUSTLINE_SECRET"


def parse_limit(value: str) -> Decimal:
    try:
        limit = Decimal(value)
    except InvalidOperation as exc:
        raise argparse.ArgumentTypeError("limit must be a decimal OGC value") from exc
    if limit <= 0:
        raise argparse.ArgumentTypeError("limit must be greater than zero")
    return limit.quantize(Decimal("0.0000001"))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Create an OGC trustline on Stellar Mainnet.")
    parser.add_argument("--account", required=True, help="Expected wallet G... address")
    parser.add_argument("--limit", type=parse_limit, default=Decimal("1000"), help="Trust limit in OGC")
    parser.add_argument("--submit", action="store_true", help="Sign and submit on Stellar Mainnet")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not StrKey.is_valid_ed25519_public_key(args.account):
        print("ERROR: account must be a valid Stellar public G... address", file=sys.stderr)
        return 2

    secret = os.environ.get(SECRET_ENV, "").strip()
    if not secret:
        print(f"ERROR: set {SECRET_ENV} through a hidden prompt", file=sys.stderr)
        return 2
    try:
        keypair = Keypair.from_secret(secret)
    except Exception:
        print(f"ERROR: {SECRET_ENV} is not a valid Stellar secret", file=sys.stderr)
        return 2
    if keypair.public_key != args.account:
        print(
            f"ERROR: entered seed controls {keypair.public_key}, not {args.account}",
            file=sys.stderr,
        )
        return 2

    server = Server(HORIZON)
    try:
        account_record = server.accounts().account_id(args.account).call()
        source_account = server.load_account(args.account)
    except NotFoundError:
        print("ERROR: account is not active on Stellar Mainnet", file=sys.stderr)
        return 2

    for balance in account_record.get("balances", []):
        if balance.get("asset_code") == ASSET_CODE and balance.get("asset_issuer") == ISSUER:
            print("ERROR: this account already has the OGC trustline", file=sys.stderr)
            return 2

    asset = Asset(ASSET_CODE, ISSUER)
    transaction = (
        TransactionBuilder(
            source_account=source_account,
            network_passphrase=Network.PUBLIC_NETWORK_PASSPHRASE,
            base_fee=server.fetch_base_fee(),
        )
        .append_change_trust_op(asset=asset, limit=f"{args.limit:.7f}")
        .add_text_memo("Buildly OGC trust")
        .set_timeout(300)
        .build()
    )

    print("Stellar network: Public/Mainnet")
    print(f"Wallet: {args.account}")
    print(f"Asset: {ASSET_CODE}")
    print(f"Issuer: {ISSUER}")
    print(f"Trust limit: {args.limit:.7f} OGC")
    if not args.submit:
        print("DRY RUN ONLY: rerun with --submit after reviewing these values.")
        return 0

    transaction.sign(keypair)
    response = server.submit_transaction(transaction)
    print(f"Submitted successfully: {response['hash']}")
    print(f"Ledger: {response['ledger']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

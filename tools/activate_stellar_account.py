#!/usr/bin/env python3
"""Activate one Stellar Mainnet account with a guarded Create Account operation.

The funding secret is read only from an environment variable and is never
printed or written. The tool does nothing without --submit.
"""

from __future__ import annotations

import argparse
import os
import sys
from decimal import Decimal, InvalidOperation

from stellar_sdk import Keypair, Network, Server, StrKey, TransactionBuilder
from stellar_sdk.exceptions import NotFoundError


HORIZON = "https://horizon.stellar.org"
SECRET_ENV = "OGC_ACTIVATOR_SECRET"


def parse_amount(value: str) -> Decimal:
    try:
        amount = Decimal(value)
    except InvalidOperation as exc:
        raise argparse.ArgumentTypeError("amount must be a decimal XLM value") from exc
    if amount < Decimal("1"):
        raise argparse.ArgumentTypeError("activation amount must be at least 1 XLM")
    return amount.quantize(Decimal("0.0000001"))


def native_balance(account: dict) -> Decimal:
    for balance in account.get("balances", []):
        if balance.get("asset_type") == "native":
            return Decimal(balance["balance"])
    return Decimal("0")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create and optionally submit a Stellar Mainnet account-activation transaction."
    )
    parser.add_argument("--destination", required=True, help="Inactive destination G... address")
    parser.add_argument("--amount", type=parse_amount, default=Decimal("3"), help="Starting XLM balance")
    parser.add_argument("--submit", action="store_true", help="Sign and submit on Stellar Mainnet")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not StrKey.is_valid_ed25519_public_key(args.destination):
        print("ERROR: destination must be a valid Stellar public G... address", file=sys.stderr)
        return 2

    secret = os.environ.get(SECRET_ENV, "").strip()
    if not secret:
        print(f"ERROR: set {SECRET_ENV} through a hidden prompt before running this tool", file=sys.stderr)
        return 2
    try:
        source_keypair = Keypair.from_secret(secret)
    except Exception:
        print(f"ERROR: {SECRET_ENV} is not a valid Stellar secret", file=sys.stderr)
        return 2

    server = Server(HORIZON)
    try:
        server.load_account(args.destination)
    except NotFoundError:
        pass
    else:
        print("ERROR: destination is already active; refusing to create it again", file=sys.stderr)
        return 2

    try:
        source_record = server.accounts().account_id(source_keypair.public_key).call()
        source_account = server.load_account(source_keypair.public_key)
    except NotFoundError:
        print("ERROR: funding account is not active on Stellar Mainnet", file=sys.stderr)
        return 2

    balance = native_balance(source_record)
    if balance < args.amount + Decimal("1"):
        print(
            f"ERROR: funding account has {balance:.7f} XLM; keep at least 1 XLM after activation",
            file=sys.stderr,
        )
        return 2

    base_fee = server.fetch_base_fee()
    transaction = (
        TransactionBuilder(
            source_account=source_account,
            network_passphrase=Network.PUBLIC_NETWORK_PASSPHRASE,
            base_fee=base_fee,
        )
        .append_create_account_op(
            destination=args.destination,
            starting_balance=f"{args.amount:.7f}",
        )
        .add_text_memo("Buildly marketplace")
        .set_timeout(300)
        .build()
    )

    print("Stellar network: Public/Mainnet")
    print(f"Funding account: {source_keypair.public_key}")
    print(f"Destination: {args.destination}")
    print(f"Starting balance: {args.amount:.7f} XLM")
    if not args.submit:
        print("DRY RUN ONLY: rerun with --submit after reviewing these values.")
        return 0

    transaction.sign(source_keypair)
    response = server.submit_transaction(transaction)
    print(f"Submitted successfully: {response['hash']}")
    print(f"Ledger: {response['ledger']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

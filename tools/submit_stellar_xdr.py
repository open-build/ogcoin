#!/usr/bin/env python3
"""Review, sign, and optionally submit one Stellar Mainnet XDR.

The signing seed is read only from OGC_PAYER_SECRET. This tool is intended for
XDR produced locally by create_impact_payment_xdr.py and never writes the seed.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from stellar_sdk import Keypair, Network, Server, TransactionEnvelope


HORIZON = "https://horizon.stellar.org"
SECRET_ENV = "OGC_PAYER_SECRET"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Review and optionally submit a Stellar Mainnet XDR.")
    parser.add_argument("--xdr", required=True, help="Path to an unsigned transaction envelope")
    parser.add_argument("--expected-source", required=True, help="Expected payer G... address")
    parser.add_argument("--submit", action="store_true", help="Sign and submit to Stellar Mainnet")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    secret = os.environ.get(SECRET_ENV, "").strip()
    if not secret:
        print(f"ERROR: set {SECRET_ENV} through a hidden prompt", file=sys.stderr)
        return 2
    try:
        keypair = Keypair.from_secret(secret)
    except Exception:
        print(f"ERROR: {SECRET_ENV} is not a valid Stellar seed", file=sys.stderr)
        return 2
    if keypair.public_key != args.expected_source:
        print(f"ERROR: entered seed controls {keypair.public_key}, not {args.expected_source}", file=sys.stderr)
        return 2

    try:
        envelope = TransactionEnvelope.from_xdr(
            Path(args.xdr).read_text(encoding="utf-8").strip(),
            Network.PUBLIC_NETWORK_PASSPHRASE,
        )
    except Exception as exc:
        print(f"ERROR: invalid transaction XDR: {exc}", file=sys.stderr)
        return 2
    source = envelope.transaction.source.account_id
    if source != args.expected_source:
        print(f"ERROR: XDR source is {source}, not {args.expected_source}", file=sys.stderr)
        return 2

    memo = envelope.transaction.memo.memo_text.decode("utf-8")
    print("Stellar network: Public/Mainnet")
    print(f"Source: {source}")
    print(f"Memo: {memo}")
    print(f"Operation count: {len(envelope.transaction.operations)}")
    print(f"Transaction hash: {envelope.hash_hex()}")
    if not args.submit:
        print("DRY RUN ONLY: rerun with --submit after reviewing the manifest and XDR.")
        return 0

    envelope.sign(keypair)
    response = Server(HORIZON).submit_transaction(envelope)
    print(f"Submitted successfully: {response['hash']}")
    print(f"Ledger: {response['ledger']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

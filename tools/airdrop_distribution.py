#!/usr/bin/env python3
"""Build one atomic, unsigned distribution batch. No signing or submission."""
import argparse
import json
import re
from decimal import Decimal
from pathlib import Path

from stellar_sdk import Asset, Network, Server, StrKey, TransactionBuilder
from distribution_policy import SOURCE, PUBLIC, LIMITS, FEE, APPROVAL, validate_recovery

ISSUER = "GDSIFZE6L35WW2VMI2GDEA44HO34QNAAXTC473ZQDQZEUM2HGCC6GY57"
OGC = Asset("OGC", ISSUER)
ROOT = Path(__file__).resolve().parents[1]


def available(account, receiving=False):
    for line in account["balances"]:
        if line.get("asset_code") == "OGC" and line.get("asset_issuer") == ISSUER and line["is_authorized"]:
            balance = Decimal(line["balance"])
            if receiving:
                return Decimal(line["limit"]) - balance - Decimal(line["buying_liabilities"])
            return balance - Decimal(line["selling_liabilities"])
    raise ValueError("Missing authorized OGC trustline")


def validate_batch(addresses, amount):
    if not re.fullmatch(r"[1-3](?:\.\d{1,7})?", amount) or Decimal(amount) > 3:
        raise ValueError("Choose a fixed 1–3 OGC amount with at most seven decimals")
    if not 1 <= len(addresses) <= 25 or len(set(addresses)) != len(addresses):
        raise ValueError("Supply 1–25 unique approved recipients")
    reserved = {a["address"] for a in json.loads((ROOT/"data/transparency-log.json").read_text())["accounts"]}
    for address in addresses:
        if not StrKey.is_valid_ed25519_public_key(address) or address in reserved or address in {ISSUER, SOURCE, APPROVAL}:
            raise ValueError("Invalid recipient or reserved project account")


def build(server, addresses, amount, recovery):
    validate_batch(addresses, amount)
    validate_recovery(recovery)
    if recovery in addresses:
        raise ValueError("Recovery signer cannot receive this batch")
    source = server.load_account(SOURCE)
    data = source.raw_data
    expected = {SOURCE: 1, APPROVAL: 1, recovery: 1}
    if (source.account.account_id != SOURCE or data["thresholds"] != LIMITS
            or {s["key"]: s["weight"] for s in data["signers"]} != expected):
        raise ValueError("Distribution 2-of-3 policy not verified. No airdrop built.")
    if available(data) < Decimal(amount)*len(addresses):
        raise ValueError("Insufficient distribution inventory")
    tx = TransactionBuilder(source, Network.PUBLIC_NETWORK_PASSPHRASE, base_fee=FEE)
    for address in addresses:
        if available(server.load_account(address).raw_data, receiving=True) < Decimal(amount):
            raise ValueError("Recipient trustline has insufficient capacity")
        tx.append_payment_op(address, OGC, amount)
    return tx.set_timeout(600).build()


def main(*, preview=False):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--recipients", type=Path, required=True, help="Private opt-in G addresses, one per line")
    parser.add_argument("--amount", required=True, help="Fixed amount per recipient")
    parser.set_defaults(recovery=None)
    if not preview:
        parser.add_argument("--recovery", help="Confirmed distribution recovery public key. Omit for offline preview.")
    args = parser.parse_args()
    rows = [line.strip() for line in args.recipients.read_text().splitlines() if line.strip()]
    validate_batch(rows, args.amount)
    print(f"From {SOURCE} to {len(rows)} accounts, total {Decimal(args.amount)*len(rows)} OGC")
    if not args.recovery:
        print("Offline preview only. No trustlines checked or transaction created.")
        return
    envelope = build(Server(PUBLIC), rows, args.amount, args.recovery)
    print("Unsigned mainnet XDR. Review all destinations privately and obtain two signatures.")
    print(envelope.to_xdr())


if __name__ == "__main__":
    main()

"""Public inspection and unsigned mainnet handoff. Only disposable testnet keys ever sign."""
import argparse
import itertools
from decimal import Decimal

import requests
from stellar_sdk import Asset, Keypair, Network, Server, Signer, StrKey, TransactionBuilder
from stellar_sdk.exceptions import BadRequestError

SOURCE = "GDD6IVZJVY3ZFWJ5T5BCZDURLF64ZTQJDDR5X5A7XEDJYTEC6ISDGWZB"
APPROVAL = "GAPBRE2R7EQXWA5DXTI2DNPFFL24DXJ7UQ5AL453CV7M3E2V2B64E473"
GRANT = "GAY2LYDC2YSAQ4VBQTG64LFZZHUB52UP3ACBTWLBWBDFBNH3ZCIWYFQV"
TREASURY_RECOVERY = "GBBFU6277F7XXRI3IF3J4FUE4YZTE5EO4KDNHAWAFSOGKXT6LJKQHVF5"
PUBLIC = "https://horizon.stellar.org"
TEST = "https://horizon-testnet.stellar.org"
LIMITS = dict(low_threshold=2, med_threshold=2, high_threshold=2)
FEE = 1000


def policy(account, network, approval, recovery):
    if network == Network.PUBLIC_NETWORK_PASSPHRASE and (
        account.account.account_id != SOURCE or approval != APPROVAL or recovery != GRANT
    ):
        raise ValueError("Mainnet signer list differs from approved distribution policy")
    if len({account.account.account_id, approval, recovery}) != 3 or not all(
        StrKey.is_valid_ed25519_public_key(k) for k in (approval, recovery)
    ):
        raise ValueError("Need two distinct public keys separate from the master")
    tx = TransactionBuilder(account, network, base_fee=FEE)
    for address in (approval, recovery):
        tx.append_set_options_op(signer=Signer.ed25519_public_key(address, 1))
    return tx.append_set_options_op(master_weight=1, **LIMITS).set_timeout(600).build()


def rehearse():
    keys = [Keypair.random() for _ in range(3)]
    master, approval, recovery = [k.public_key for k in keys]
    server = Server(TEST)
    requests.get("https://friendbot.stellar.org/", params={"addr": master}, timeout=45).raise_for_status()
    tx = policy(server.load_account(master), Network.TESTNET_NETWORK_PASSPHRASE, approval, recovery)
    tx.sign(keys[0])
    print("Testnet policy", server.submit_transaction(tx)["hash"], flush=True)
    for signers in [*(itertools.combinations(keys, 1)), *(itertools.combinations(keys, 2))]:
        tx = (TransactionBuilder(server.load_account(master), Network.TESTNET_NETWORK_PASSPHRASE, FEE)
              .append_payment_op(master, Asset.native(), "0.0000001").set_timeout(90).build())
        for key in signers:
            tx.sign(key)
        try:
            result = server.submit_transaction(tx)
        except BadRequestError as exc:
            if len(signers) != 1 or exc.extras["result_codes"]["transaction"] != "tx_bad_auth":
                raise
            print("Single signer correctly rejected", flush=True)
        else:
            if len(signers) != 2:
                raise RuntimeError("Unexpected single-signer authorization")
            print("Pair accepted", result["hash"], flush=True)


def validate_recovery(key):
    if key != GRANT:
        raise ValueError("Expected the approved grant public key for distribution recovery")


def inspect(keys=None):
    if keys:
        if keys[0] != APPROVAL:
            raise ValueError("Expected the existing treasury approval signer")
        validate_recovery(keys[1])
    server = Server(PUBLIC)
    account = server.load_account(SOURCE)
    data = account.raw_data
    weights = {s["key"]: s["weight"] for s in data["signers"]}
    print("Distribution", SOURCE, data["thresholds"], weights)
    if keys and weights == {SOURCE: 1, keys[0]: 1, keys[1]: 1} and len(weights) == 3 and data["thresholds"] == LIMITS:
        print("Verified on mainnet")
        return
    if weights != {SOURCE: 1} or any(data["thresholds"].values()):
        raise ValueError("Unexpected policy. Stop and review live signers.")
    ledger = server.ledgers().order(desc=True).limit(1).call()["_embedded"]["records"][0]
    base = int(ledger["base_reserve_in_stroops"])
    reserve = base * (4 + data["subentry_count"] + data["num_sponsoring"] - data["num_sponsored"])
    native = next(b for b in data["balances"] if b["asset_type"] == "native")
    free = (Decimal(native["balance"]) - Decimal(native["selling_liabilities"])) * 10**7
    print("Single signer. Remaining XLM after proposed reserve and max fee:", (free-reserve-3*FEE)/10**7)
    if free < reserve + 3*FEE:
        raise ValueError("Insufficient available XLM")
    if keys:
        if len(set(keys)) != 2:
            raise ValueError("Duplicate signer")
        tx = policy(account, Network.PUBLIC_NETWORK_PASSPHRASE, *keys)
        print("UNSIGNED, expires in 10 minutes. Verify both keys and all three SetOptions operations.")
        print(tx.to_xdr())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--rehearse", action="store_true")
    group.add_argument("--backed-up-public-keys", nargs=2, metavar=("APPROVAL", "RECOVERY"))
    args = parser.parse_args()
    if args.rehearse:
        rehearse()
    else:
        inspect(args.backed_up_public_keys)

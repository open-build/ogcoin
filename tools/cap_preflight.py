"""Read-only mainnet checks. Optional short-lived unsigned XDR. No credentials or submission."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path

import requests
from stellar_sdk import (Address, Asset, Network, Server, SorobanServer, TransactionBuilder,
                         TransactionEnvelope, Signer, scval, xdr)
from rehearse_cap import lock, require

ISSUER = "GDSIFZE6L35WW2VMI2GDEA44HO34QNAAXTC473ZQDQZEUM2HGCC6GY57"
SECOND = "GBZAC66WWHFU2FEOG5KECSEVR6EJO7BYK63UGB52SENDN4JEJTJEVK5L"
DOMAIN = "www.opengreencoin.com"
NETWORK = Network.PUBLIC_NETWORK_PASSPHRASE
RPCS = ("https://mainnet.sorobanrpc.com", "https://soroban-rpc.mainnet.stellar.gateway.fm")
ASSET = Asset("OGC", ISSUER)
CONTRACT = ASSET.contract_id(NETWORK)
ROOT = Path(__file__).resolve().parents[1]


def check_account(data):
    require(data["account_id"] == ISSUER and data["home_domain"] == DOMAIN, "Issuer or domain changed")
    require(data["last_modified_ledger"] == 62691902 and int(data["sequence"]) == 256003282319704105,
            "Issuer changed since review")
    require(data["thresholds"] == dict(low_threshold=1,med_threshold=2,high_threshold=2),
            "Thresholds changed")
    require(len(data["signers"]) == 2 and
            {s["key"]:s["weight"] for s in data["signers"]} == {ISSUER:1,SECOND:1}, "Signer mismatch")
    require(not any(data["flags"].values()) and not data["data"] and data["subentry_count"] == 1
            and not data["num_sponsoring"] and not data["num_sponsored"], "Review issuer controls or liabilities")
    native, = data["balances"]
    require(native["asset_type"]=="native" and Decimal(native["selling_liabilities"]) == 0
            and Decimal(native["buying_liabilities"]) == 0, "Unexpected issuer balance")
    return native["balance"]


def check_supply(records):
    asset, = records
    require(asset["asset_code"]=="OGC" and asset["asset_issuer"]==ISSUER, "Unexpected asset")
    trust = sum(Decimal(x) for x in asset["balances"].values())
    claim = Decimal(asset["claimable_balances_amount"])
    require(trust==999999500 and claim==500 and asset["num_claimable_balances"]==1
            and Decimal(asset["liquidity_pools_amount"])==0 and Decimal(asset["contracts_amount"])==0,
            "Supply components changed. Reconcile before proceeding.")
    return str(trust+claim)


def check_contract(endpoint, account, ledger):
    rpc = SorobanServer(endpoint)
    require(rpc.get_network().passphrase == NETWORK, "RPC network mismatch")
    key = xdr.LedgerKey(type=xdr.LedgerEntryType.CONTRACT_DATA,
        contract_data=xdr.LedgerKeyContractData(Address(CONTRACT).to_xdr_sc_address(),
            xdr.SCVal(xdr.SCValType.SCV_LEDGER_KEY_CONTRACT_INSTANCE),
            xdr.ContractDataDurability.PERSISTENT))
    entries = rpc.get_ledger_entries([key])
    require(not entries.entries and abs(entries.latest_ledger-ledger)<15,
            "Contract present or stale data. Review its administrator before proceeding.")
    # A conflicting existing contract or a restore request requires separate review.
    # Simulate only. Never broadcast a deployment.
    from stellar_sdk import Account
    probe = TransactionBuilder(Account(ISSUER,account.sequence), NETWORK, base_fee=1000)
    draft = probe.append_create_stellar_asset_contract_from_asset_op(ASSET).set_timeout(60).build()
    result = rpc.simulate_transaction(draft)
    require(not result.error and not result.restore_preamble and result.results
            and abs(result.latest_ledger-ledger)<15, "Check asset contract deployment/admin or RPC freshness")
    addr = scval.from_address(xdr.SCVal.from_xdr(result.results[0].xdr)).address
    require(addr==CONTRACT, "Asset contract mismatch")
    return result.latest_ledger


def unsigned(account):
    require(account.account.account_id==ISSUER, "Wrong source")
    built = lock(TransactionBuilder(account,NETWORK,base_fee=1000),SECOND).set_timeout(300).build()
    env = TransactionEnvelope.from_xdr(built.to_xdr(),NETWORK)
    op, = env.transaction.operations
    expected = dict(master_weight=0,low_threshold=2,med_threshold=2,high_threshold=2,
                    signer=Signer.ed25519_public_key(SECOND,0),set_flags=4)
    require(not env.signatures and env.transaction.fee==1000 and type(op).__name__=="SetOptions"
            and {k:v for k,v in vars(op).items() if v is not None}==expected, "Unexpected lock operation")
    return env


def run(build=False):
    server = Server("https://horizon.stellar.org")
    require(server.root().call()["network_passphrase"]==NETWORK,"Network mismatch")
    ledger = server.ledgers().order(desc=True).limit(1).call()["_embedded"]["records"][0]
    closed = datetime.fromisoformat(ledger["closed_at"].replace("Z","+00:00"))
    require(abs((datetime.now(timezone.utc)-closed).total_seconds())<180, "Stale ledger")
    account = server.load_account(ISSUER)
    native = check_account(account.raw_data)
    total = check_supply(server.assets().for_issuer(ISSUER).limit(200).call()["_embedded"]["records"])
    meta = requests.get(f"https://{DOMAIN}/.well-known/stellar.toml",timeout=15,allow_redirects=False)
    require(meta.status_code==200 and meta.content==(ROOT/".well-known/stellar.toml").read_bytes(),
            "Published asset metadata differs from local copy")
    probes = {url:check_contract(url,account,ledger["sequence"]) for url in RPCS}
    require(server.load_account(ISSUER).sequence==account.sequence, "Issuer changed during checks")
    print(json.dumps(dict(ledger=ledger["sequence"],closed_at=ledger["closed_at"],issuer=ISSUER,
                          domain=DOMAIN,metadata_sha256=hashlib.sha256(meta.content).hexdigest(),
                          outstanding_ogc=total,issuer_xlm=native,contract=CONTRACT,
                          simulated_creation_only=probes,mainnet_locked=False)))
    if build:
        print(unsigned(account).to_xdr())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--unsigned-after-review",action="store_true",
                        help="Only after independent approval, print an unsigned five-minute envelope")
    run(parser.parse_args().unsigned_after_review)

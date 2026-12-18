"""Prepare only the 2025 issuance correction. No keys, signatures or submission."""
from decimal import Decimal
from stellar_sdk import Network, Server, TransactionBuilder
from airdrop_distribution import available, OGC, ISSUER, PUBLIC, FEE

HOLDER = "GBZAC66WWHFU2FEOG5KECSEVR6EJO7BYK63UGB52SENDN4JEJTJEVK5L"
SEQUENCE = 256003411168722947


def prepare(server):
    source = server.load_account(HOLDER)
    if source.account.account_id != HOLDER or source.sequence != SEQUENCE:
        raise ValueError("Account sequence changed. Reconcile before attempting another burn.")
    if available(source.raw_data) != Decimal("9501.37"):
        raise ValueError("Unexpected holder balance or open liability")
    records = server.assets().for_code("OGC").for_issuer(ISSUER).call()["_embedded"]["records"]
    asset, = records
    outstanding = sum(Decimal(v) for v in asset["balances"].values())
    outstanding += sum(Decimal(asset[k]) for k in ("claimable_balances_amount","contracts_amount","liquidity_pools_amount"))
    if outstanding != Decimal("1000000001.37"):
        raise ValueError("Unexpected supply. Stop and reconcile.")
    return (TransactionBuilder(source, Network.PUBLIC_NETWORK_PASSPHRASE, base_fee=FEE)
            .append_payment_op(ISSUER, OGC, "1.37")
            .add_text_memo("OGC supply correction")
            .set_timeout(86400).build())


if __name__ == "__main__":
    print(prepare(Server(PUBLIC)).to_xdr())

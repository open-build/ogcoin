#!/usr/bin/env python3
"""Reproduce the public OGC supply and organizational-wallet reconciliation."""

import json
from decimal import Decimal
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
TRANSPARENCY_PATH = ROOT / "data" / "transparency-log.json"
ISSUER = "GDSIFZE6L35WW2VMI2GDEA44HO34QNAAXTC473ZQDQZEUM2HGCC6GY57"
HORIZON = "https://horizon.stellar.org"


def fetch_json(path: str, params: dict | None = None) -> dict:
    """Fetch one public Horizon resource with a bounded timeout."""
    query = f"?{urlencode(params)}" if params else ""
    with urlopen(f"{HORIZON}{path}{query}", timeout=15) as response:
        return json.load(response)


def main() -> None:
    """Print a current JSON reconciliation without modifying repository files."""
    transparency = json.loads(TRANSPARENCY_PATH.read_text(encoding="utf-8"))
    roles = {account["address"]: account["role"] for account in transparency["accounts"]}
    page = fetch_json("/accounts", {"asset": f"OGC:{ISSUER}", "limit": 200})
    accounts = []
    organizational = Decimal("0")
    non_organizational = Decimal("0")
    for account in page["_embedded"]["records"]:
        balance = next(
            Decimal(item["balance"])
            for item in account["balances"]
            if item.get("asset_code") == "OGC" and item.get("asset_issuer") == ISSUER
        )
        role = roles.get(account["account_id"], "non_organizational")
        if role == "non_organizational":
            non_organizational += balance
        else:
            organizational += balance
        accounts.append({"role": role, "address": account["account_id"], "balance_ogc": f"{balance:.7f}"})
    assets = fetch_json("/assets", {"asset_code":"OGC", "asset_issuer":ISSUER})
    asset, = assets["_embedded"]["records"]
    trust = sum(Decimal(value) for value in asset["balances"].values())
    if trust != organizational + non_organizational or len(accounts) >= 200:
        raise ValueError("Account listing incomplete or ledger changed. Reconcile before reporting.")
    other = {k: Decimal(asset[k]) for k in (
        "claimable_balances_amount", "liquidity_pools_amount", "contracts_amount")}
    report = {
        "network": "Stellar Public Network",
        "asset": f"OGC:{ISSUER}",
        "authorized_trustlines": asset["accounts"]["authorized"],
        "trustline_balance_ogc": f"{trust:.7f}",
        **{k: f"{v:.7f}" for k,v in other.items()},
        "outstanding_supply_ogc": f"{trust + sum(other.values()):.7f}",
        "organizational_balances_ogc": f"{organizational:.7f}",
        "non_organizational_balances_ogc": f"{non_organizational:.7f}",
        "accounts": sorted(accounts, key=lambda item: item["role"]),
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()

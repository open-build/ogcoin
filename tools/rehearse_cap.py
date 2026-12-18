"""One disposable Stellar testnet rehearsal. No file-based keys or mainnet transaction path."""
import json
import time
import requests
from stellar_sdk import (Asset, AuthorizationFlag, Keypair, Network, Server, Signer,
                         SorobanServer, TransactionBuilder, scval, Address, xdr)
from stellar_sdk.exceptions import BadRequestError

TEST = Network.TESTNET_NETWORK_PASSPHRASE
HORIZON = "https://horizon-testnet.stellar.org"
RPC = "https://soroban-testnet.stellar.org"
CAP = "1000000000"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def lock(builder, cosigner):
    # A single operation removes both signing powers simultaneously.
    return builder.append_set_options_op(
        signer=Signer.ed25519_public_key(cosigner, 0), master_weight=0,
        set_flags=AuthorizationFlag.AUTHORIZATION_IMMUTABLE,
        low_threshold=2, med_threshold=2, high_threshold=2)


def main():
    server, rpc = Server(HORIZON), SorobanServer(RPC)
    require(server.root().call()["network_passphrase"] == TEST, "Unexpected Horizon network")
    require(rpc.get_network().passphrase == TEST, "Unexpected RPC network")
    issuer, cosigner, dist, buyer, shop, treasury, recovery = [Keypair.random() for _ in range(7)]
    asset = Asset("OGC", issuer.public_key)
    contract = asset.contract_id(TEST)
    report = {"network": "testnet", "issuer": issuer.public_key, "contract": contract, "events": {}}

    def builder(key):
        return TransactionBuilder(server.load_account(key.public_key), TEST, base_fee=1000)

    def submit(name, tx, keys, *, reject=False):
        require(tx.network_passphrase == TEST, "Only testnet is allowed")
        for key in keys:
            tx.sign(key)
        try:
            result = server.submit_transaction(tx)
        except BadRequestError as exc:
            codes = exc.extras["result_codes"]
            if not reject or codes.get("transaction") != "tx_bad_auth":
                raise
            report["events"][name] = {"rejected": "tx_bad_auth", "attempt_hash": tx.hash_hex()}
        else:
            require(result["successful"] and not reject, "Unexpected outcome for " + name)
            report["events"][name] = {"hash": result["hash"], "ledger": result["ledger"]}
        print(name, report["events"][name], flush=True)

    def send(name, draft, *keys, reject=False):
        submit(name, draft.set_timeout(180).build(), keys, reject=reject)

    def balances():
        result = {}
        for role, key in [("distribution",dist),("buyer",buyer),("merchant",shop),("treasury",treasury)]:
            lines = server.load_account(key.public_key).raw_data["balances"]
            result[role] = next(line["balance"] for line in lines if line.get("asset_code")=="OGC"
                                and line.get("asset_issuer")==issuer.public_key)
        return result

    requests.get("https://friendbot.stellar.org/", params={"addr": issuer.public_key}, timeout=60).raise_for_status()
    print("Test issuer", issuer.public_key, flush=True)
    setup = builder(issuer)
    for key in (dist,buyer,shop,treasury):
        setup.append_create_account_op(key.public_key,"100")
    setup.append_change_trust_op(asset, source=dist.public_key)
    setup.append_payment_op(dist.public_key, asset, CAP)
    setup.append_set_options_op(home_domain="testnet.invalid", signer=Signer.ed25519_public_key(cosigner.public_key,1),
                                low_threshold=1, med_threshold=2, high_threshold=2)
    send("issue_and_configure", setup, issuer, dist)
    draft = builder(dist).append_create_stellar_asset_contract_from_asset_op(asset).set_timeout(180).build()
    submit("deploy_asset_contract", rpc.prepare_transaction(draft), [dist])
    time.sleep(5)
    query = builder(dist).append_invoke_contract_function_op(contract,"admin").set_timeout(180).build()
    sim = rpc.simulate_transaction(query)
    require(not sim.error and sim.results, str(sim.error))
    admin = scval.from_address(xdr.SCVal.from_xdr(sim.results[0].xdr)).address
    require(admin == issuer.public_key, "Contract mint authority is not the issuer")
    report["asset_contract_admin"] = admin
    send("protect_distribution", builder(dist)
         .append_set_options_op(signer=Signer.ed25519_public_key(cosigner.public_key,1))
         .append_set_options_op(signer=Signer.ed25519_public_key(recovery.public_key,1))
         .append_set_options_op(low_threshold=2,med_threshold=2,high_threshold=2), dist)
    send("lock",lock(builder(issuer),cosigner.public_key),issuer,cosigner)
    state = server.load_account(issuer.public_key).raw_data
    require(not any(s["weight"] for s in state["signers"]) and state["flags"]["auth_immutable"]
            and set(state["thresholds"].values())=={2}, "Issuer still has authority")
    report["locked_signers"] = state["signers"]
    report["locked_thresholds"] = state["thresholds"]
    send("classic_issue",builder(issuer).append_payment_op(dist.public_key,asset,"1"),issuer,cosigner,reject=True)
    send("restore_keys",builder(issuer).append_set_options_op(master_weight=1),issuer,cosigner,reject=True)
    time.sleep(4)
    mint = builder(issuer).append_invoke_contract_function_op(contract,"mint",
            [scval.to_address(Address(dist.public_key)),scval.to_int128(10000000)]).set_timeout(180).build()
    submit("contract_mint",rpc.prepare_transaction(mint),[issuer,cosigner],reject=True)
    trust = builder(buyer)
    for key in (buyer,shop,treasury):
        trust.append_change_trust_op(asset, source=key.public_key)
    send("new_trustlines",trust,buyer,shop,treasury)
    send("reward",builder(dist).append_payment_op(buyer.public_key,asset,"10"),dist,recovery)
    send("purchase",builder(buyer).append_payment_op(shop.public_key,asset,"9.5")
         .append_payment_op(treasury.public_key,asset,"0.5"),buyer)
    report["purchase_balances"] = balances()
    require(list(report["purchase_balances"].values())==["999999990.0000000","0.0000000","9.5000000","0.5000000"],"Wrong split")
    send("refund",builder(shop).append_payment_op(buyer.public_key,asset,"9.5")
         .append_payment_op(buyer.public_key,asset,"0.5",source=treasury.public_key),shop,treasury)
    report["final_balances"] = balances()
    require(list(report["final_balances"].values())==["999999990.0000000","10.0000000","0.0000000","0.0000000"],"Wrong refund")
    print(json.dumps(report,sort_keys=True))


if __name__ == "__main__":
    main()

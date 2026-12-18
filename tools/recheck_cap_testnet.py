from stellar_sdk import Asset, AuthorizationFlag, Keypair, Network, Server, Signer, TransactionBuilder, Claimant
from stellar_sdk.exceptions import BadRequestError
import requests, json

net = Network.TESTNET_NETWORK_PASSPHRASE
s = Server("https://horizon-testnet.stellar.org")
if s.root().call()['network_passphrase'] != net:
    raise RuntimeError("Unexpected network")
i, c, d, b = [Keypair.random() for _ in range(4)]
asset = Asset("OGC", i.public_key)
requests.get("https://friendbot.stellar.org/", params={"addr": i.public_key}, timeout=60).raise_for_status()
results = {"test_issuer": i.public_key}

def start(k):
    return TransactionBuilder(s.load_account(k.public_key), net, base_fee=1000)

def run(name, builder, *keys, reject=False):
    tx = builder.set_timeout(180).build()
    for k in keys:
        tx.sign(k)
    try:
        response = s.submit_transaction(tx)
    except BadRequestError as e:
        if not reject or e.extras["result_codes"]["transaction"] != "tx_bad_auth":
            raise
        results[name] = "tx_bad_auth"
    else:
        if reject:
            raise RuntimeError("Unexpected success")
        results[name] = response["hash"]

run("setup", start(i).append_create_account_op(d.public_key, "100")
    .append_create_account_op(b.public_key, "100")
    .append_change_trust_op(asset, source=d.public_key)
    .append_payment_op(d.public_key, asset, "1000000000")
    .append_set_options_op(signer=Signer.ed25519_public_key(c.public_key, 1),
                           low_threshold=1, med_threshold=2, high_threshold=2), i, d)
run("lock", start(i).append_set_options_op(master_weight=0,
    signer=Signer.ed25519_public_key(c.public_key, 0), low_threshold=2,
    med_threshold=2, high_threshold=2, set_flags=AuthorizationFlag.AUTHORIZATION_IMMUTABLE), i, c)
run("issue_minimum", start(i).append_payment_op(d.public_key, asset, "0.0000001"), i, c, reject=True)
run("restore", start(i).append_set_options_op(master_weight=1), i, c, reject=True)
run("delivery", start(d).append_change_trust_op(asset, source=b.public_key)
    .append_payment_op(b.public_key, asset, "2")
    .append_create_claimable_balance_op(asset, "500", [Claimant(b.public_key)]), d, b)
run("return_one", start(b).append_payment_op(i.public_key, asset, "1"), b)
print(json.dumps(results, indent=2))

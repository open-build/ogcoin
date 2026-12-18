import unittest
from unittest.mock import MagicMock

from stellar_sdk import Account, Keypair, Network
import airdrop_distribution as drop
import distribution_policy as policy
import prepare_supply_burn as burn


def account(address, balance, sequence=1):
    a = Account(address, sequence)
    a.raw_data = {"balances": [dict(asset_code="OGC", asset_issuer=drop.ISSUER,
                                    balance=balance, limit="1000000000", is_authorized=True,
                                    buying_liabilities="0", selling_liabilities="0")]}
    return a


class Controls(unittest.TestCase):
    def setUp(self):
        self.recovery, self.buyer = policy.GRANT, Keypair.random().public_key
        self.source = account(drop.SOURCE, "20")
        self.source.raw_data.update(thresholds=policy.LIMITS.copy(),
            signers=[dict(key=k, weight=1) for k in (drop.SOURCE, policy.APPROVAL, self.recovery)])
        self.dest = account(self.buyer, "0")
        self.server = MagicMock()
        self.server.load_account.side_effect = {drop.SOURCE: self.source, self.buyer: self.dest}.__getitem__

    def batch(self):
        return drop.build(self.server, [self.buyer], "1.37", self.recovery)

    def test_distribution_only(self):
        tx = self.batch()
        op, = tx.transaction.operations
        self.assertEqual(tx.transaction.source.account_id, drop.SOURCE)
        self.assertIsNone(op.source)
        self.assertEqual(op.asset, drop.OGC)
        self.assertEqual(op.destination.account_id, self.buyer)
        self.assertFalse(tx.signatures)
        self.server.submit_transaction.assert_not_called()

    def test_bad_policy(self):
        self.source.raw_data["thresholds"]["low_threshold"] = 1
        with self.assertRaises(ValueError):
            self.batch()
        for k in (policy.APPROVAL, policy.TREASURY_RECOVERY, drop.SOURCE, drop.ISSUER, self.buyer):
            with self.assertRaises(ValueError):
                policy.validate_recovery(k)

    def test_missing_capacity(self):
        self.dest.raw_data["balances"][0]["limit"] = "1"
        with self.assertRaises(ValueError):
            self.batch()
        self.dest.raw_data["balances"][0]["asset_issuer"] = self.buyer
        with self.assertRaises(ValueError):
            self.batch()

    def test_bad_list(self):
        for rows in ([self.buyer]*2, [], [drop.ISSUER], [drop.SOURCE], ["bad"]):
            with self.assertRaises(ValueError):
                drop.validate_batch(rows, "1")
        for amount in ("NaN", "-1", "3.1", "1.00000001"):
            with self.assertRaises(ValueError):
                drop.validate_batch([self.buyer], amount)

    def test_correction_once(self):
        holder = account(burn.HOLDER, "9501.37", burn.SEQUENCE)
        self.server.load_account.side_effect = None
        self.server.load_account.return_value = holder
        self.server.assets().for_code().for_issuer().call.return_value = {"_embedded":{"records":[{
            "balances":{"authorized":"999999501.37"}, "contracts_amount":"0",
            "claimable_balances_amount":"500","liquidity_pools_amount":"0"}]}}
        tx = burn.prepare(self.server)
        op, = tx.transaction.operations
        self.assertEqual((op.destination.account_id, op.amount, op.asset), (drop.ISSUER,"1.37",drop.OGC))
        self.assertEqual(tx.transaction.source.account_id, burn.HOLDER)
        self.assertFalse(tx.signatures)
        with self.assertRaises(ValueError):
            burn.prepare(self.server)

    def test_reject_unapproved_mainnet_signer(self):
        with self.assertRaises(ValueError):
            policy.policy(self.source, Network.PUBLIC_NETWORK_PASSPHRASE, policy.APPROVAL, self.buyer)
        with self.assertRaises(ValueError):
            policy.policy(self.source, Network.PUBLIC_NETWORK_PASSPHRASE, policy.TREASURY_RECOVERY, policy.GRANT)

    def test_policy_transaction(self):
        tx = policy.policy(self.source, Network.PUBLIC_NETWORK_PASSPHRASE, policy.APPROVAL, self.recovery)
        a,b,c = tx.transaction.operations
        self.assertEqual((a.signer.weight,b.signer.weight,c.master_weight),(1,1,1))
        self.assertEqual((c.low_threshold,c.med_threshold,c.high_threshold),(2,2,2))
        self.assertFalse(tx.signatures)


if __name__ == "__main__":
    unittest.main()

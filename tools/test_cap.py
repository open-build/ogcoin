import json
import unittest
from unittest.mock import patch, MagicMock
from stellar_sdk import Account, Signer
import cap_preflight as cap


class CapControls(unittest.TestCase):
    def test_exact_unsigned_operation(self):
        env = cap.unsigned(Account(cap.ISSUER, 42))
        self.assertFalse(env.signatures)
        self.assertEqual(env.network_passphrase, cap.NETWORK)
        self.assertEqual(env.transaction.source.account_id, cap.ISSUER)
        op, = env.transaction.operations
        self.assertEqual(op.signer, Signer.ed25519_public_key(cap.SECOND, 0))
        self.assertEqual((op.master_weight,op.low_threshold,op.med_threshold,op.high_threshold),(0,2,2,2))
        self.assertEqual(int(op.set_flags),4)
        with self.assertRaises(ValueError):
            cap.unsigned(Account(cap.SECOND,42))

    def test_issuer_drift(self):
        data = dict(account_id=cap.ISSUER,home_domain=cap.DOMAIN,last_modified_ledger=62691902,
                    sequence="256003282319704105",thresholds=dict(low_threshold=1,med_threshold=2,high_threshold=2),
                    signers=[dict(key=k,weight=1) for k in (cap.ISSUER,cap.SECOND)],
                    flags={"auth_required":False},data={},subentry_count=1,num_sponsoring=0,num_sponsored=0,
                    balances=[dict(asset_type="native",balance="2.9995800",selling_liabilities="0",buying_liabilities="0")])
        self.assertEqual(cap.check_account(data),"2.9995800")
        for change in [dict(home_domain="other"),dict(signers=[]),dict(sequence="1"),
                       dict(flags={"auth_required":True}),dict(subentry_count=2)]:
            with self.assertRaises(ValueError):
                cap.check_account({**data, **change})

    def test_supply_drift(self):
        asset = dict(asset_code="OGC",asset_issuer=cap.ISSUER,balances={"authorized":"999999500"},
                     claimable_balances_amount="500",num_claimable_balances=1,
                     liquidity_pools_amount="0",contracts_amount="0")
        self.assertEqual(cap.check_supply([asset]),"1000000000")
        for change in [dict(claimable_balances_amount="0"),dict(contracts_amount="0.0000001"),
                       dict(asset_issuer=cap.SECOND),dict(balances={"authorized":"999999499"})]:
            with self.assertRaises(ValueError):
                cap.check_supply([{**asset, **change}])
        with self.assertRaises(ValueError):
            cap.check_supply([asset,asset])

    @patch("cap_preflight.SorobanServer")
    def test_existing_contract_blocks_lock(self, factory):
        rpc = factory.return_value
        rpc.get_network.return_value.passphrase = cap.NETWORK
        rpc.get_ledger_entries.return_value.entries = [MagicMock()]
        with self.assertRaises(ValueError):
            cap.check_contract("unused", Account(cap.ISSUER,1), 1)
        rpc.simulate_transaction.assert_not_called()

    def test_testnet_evidence(self):
        report = json.loads((cap.ROOT/"data/cap-rehearsal.json").read_text())
        self.assertNotEqual(report["issuer"], cap.ISSUER)
        self.assertEqual(report["network"],"testnet")
        for item in ["classic_issue","restore_keys","contract_mint"]:
            self.assertEqual(report["events"][item]["rejected"],"tx_bad_auth")
        self.assertEqual(sum(s["weight"] for s in report["locked_signers"]),0)
        for field in ["purchase_balances","final_balances"]:
            self.assertEqual(sum(cap.Decimal(n) for n in report[field].values()),1000000000)


if __name__ == "__main__":
    unittest.main()

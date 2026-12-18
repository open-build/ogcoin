# OGC permanent ceiling — decision record

**No new issuance. Mainnet remains unlocked.** The proposed ceiling is 1,000,000,000 outstanding OGC for the existing Stellar issuer only. Burns can reduce the total. This does not limit sales from existing inventory or assets with the same code issued by others.

## Rehearsal

Run python3 tools/rehearse_cap.py with the pinned dependencies. Each run uses new testnet accounts and no production credentials. The December 18 UTC evidence is in [the test report](../data/cap-rehearsal.json). The distribution account used two signatures. Test merchant and treasury accounts were disposable single signers. The exercise tested ledger operations, not browser checkout or fulfillment. Failed submissions were rejected before inclusion, so their hashes are local evidence only. Testnet history may reset.

## Independent review required before a live decision

- Compare [the snapshot](../data/cap-preflight.json) to fresh reads. Confirm that the issuer has no other assets, active orders, unknown signers, sponsored entries or liabilities. Reconcile 999,999,500 OGC on trustlines and 500 claimable. Check for pending changes and coordinate a freeze with both signers. No software snapshot can guarantee that state stays unchanged.
- Confirm continued ownership and renewal of www.opengreencoin.com. The ledger domain cannot be changed after the lock. Website content can still change. Confirm no future need for issuer actions, regulatory controls, domain migration or additional issuance. Document acceptance of losing access to the issuer's remaining XLM (2.9995800 before fees at review). Never send new funds there.
- Check the Stellar Asset Contract separately. No deployed instance was seen by two RPC providers. Both accepted creation in simulation only. Any existing, archived or delegated contract requires separate review. Check for outstanding authorizations and delegated rights. Review [Stellar contract administration](https://developers.stellar.org/docs/tokens/stellar-asset-contract) and [signature rules](https://developers.stellar.org/docs/learn/fundamentals/transactions/signatures-multisig).
- An independent reviewer should reproduce the tests and sign off on the code, configuration, consequences and launch plan. Obtain a separate explicit decision to proceed. Do not sign as part of this preparation.

## After approval only

Run python3 tools/cap_preflight.py immediately before the signing ceremony. Stop if a check fails. Its optional --unsigned-after-review mode repeats the checks and emits a five-minute unsigned mainnet envelope. It never signs or submits. Verify the network, issuer, sequence and maximum fee of 0.0001 XLM in separate trusted wallets. Expect exactly one SetOptions operation. Remove the existing co-signer by setting its weight to zero, set master weight to zero, set all thresholds to two and set AUTH_IMMUTABLE. This flag alone does not cap issuance. There must be no payments, other operations or additional sources.

Both current issuer signers must independently verify and sign the same envelope. Check its hash before submitting once. Reconcile the ledger before any retry. There is no rollback. Verify the exact transaction, zero usable signing weight, thresholds, immutable flag, domain, asset contract authority, distribution permissions and total supply. Only then publish the live receipt, update monitoring and replace pending language. Keep promotional holds independent of the cap.

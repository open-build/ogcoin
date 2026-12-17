# CollabHub Publisher OGC Pilot Record

Status: production configuration complete; awaiting first known-party settlement
Recorded: 2026-07-30

## Listing

- Listing: Publisher
- URL: `https://collab.buildly.io/marketplace/app/publisher/`
- Published USD reference price: `$9.99`
- Approved fixed pilot amount: `10 OGC`
- Publisher recipient share: `9.5 OGC`
- Open Source Impact Treasury contribution: `0.5 OGC`
- Amount approved: 2026-07-30 by Gregory Lind
- Approved replacement recipient: `GCJ6SWTI46G2BEJ3LQ72WBPTEQJ3PI2AMUCC4DUSGVOLSQXC3TW6EY6A`
- Replacement status checked 2026-07-31: active on Stellar Mainnet with a verified `1000 OGC` trustline
- Flow: `official_marketplace`
- Authorized project representative and reviewer: Gregory Lind
- Support contact: `team@open.build`

## Legacy CollabHub configuration review

Before the 2026-07-31 production update, the Publisher listing pointed to:

`GC5PRFNWGGWTKVH5DLIO3QL5DV4FPBFAE26Q77BPSXCPQQWGJQVHSW7U`

This is not a newly requested Publisher account. It is the legacy locked LOBSTR funding account documented in `devdocs/LOBSTR_RECOVERY_RUNBOOK.md`. As checked on 2026-07-31:

- it is not one of the six published OGC organizational role accounts;
- it has no OGC trustline;
- its low, medium, and high thresholds are all `20`;
- its master signer has weight `10` and its custom signer controls the additional authority;
- it cannot receive OGC without first adding an OGC trustline; and
- it should not be used for the pilot unless the custom signer is available and the account is deliberately recovered and redesignated.

That checkout also derived `9.99 OGC` from the USD reference price. Production now stores a separate fixed `10.0000000 OGC` price and ignores buyer-supplied amount overrides.

## Production deployment

- CollabHub commit: `3e07a8e` (`Add fixed OGC marketplace pricing`).
- DigitalOcean deployment activated: 2026-07-31.
- Migration: `forge.0020_forgeapp_ogc_price`, applied in production.
- Live redirect smoke test: correct recipient, `10.0000000 OGC`, issuer, `official_marketplace` flow, and unique order reference.
- Smoke-test order: marked `cancelled`; no Stellar payment was requested or submitted.
- Mainnet activation transaction: `229f10d13cc9cc19b11449e1614d222772cc5f86274f117ef9a3a301c2d99378` (ledger `63734848`).
- OGC trustline transaction: `453a25710d8e751f211d28173b68dbbc17eff767a01a922816749e2066ab62ab` (ledger `63734871`).

## Pricing rule

The `$9.99` listing price is a USD reference value. It does not establish that `1 OGC = 1 USD`, and CollabHub must not describe OGC as stable or redeemable. Gregory Lind approved a fixed `10 OGC` gross amount for the first controlled rehearsal. This is a one-time pilot price, not a market exchange rate, redemption promise, or precedent for later transactions.

The checkout will atomically route `9.5 OGC` to Publisher and `0.5 OGC` to the Open Source Impact Treasury under the published impact policy.

## Activation checklist

- [x] Generate and approve a controllable Buildly marketplace-revenue address.
- [x] Activate `GCJ6...EY6A` on Stellar Mainnet with sufficient XLM reserve.
- [x] Confirm Buildly LLC, through its authorized representative, accepts OGC for this pilot.
- [x] Verify the recipient's OGC trustline in CollabHub.
- [x] Approve and record the `10 OGC` gross amount and approval date.
- [x] Enable OGC on the production Publisher listing with a fixed `10 OGC` price.
- [ ] Complete one known-party payment.
- [ ] Submit the public transaction hash to CollabHub verification.
- [ ] Confirm the order is settled only once.
- [ ] Rehearse or document the separate recipient-leg and treasury-leg refund process.

Never enter or transmit a Stellar secret key, recovery phrase, or wallet password.

## December 17, 2026 rehearsal

- [x] Read-only mainnet preflight passed for the approved Publisher and treasury trustlines at 10 OGC. This check did not create an order or submit a payment.
- [x] Local Django test with simulated Horizon responses verified the Publisher receipt and 9.5/0.5 split. Separate tests cover duplicate claims.
- [ ] Deploy the CollabHub receipt flow and migration. Recheck the listing, price, recipient and treasury capacity before signing.
- [ ] Start from the Publisher listing and keep the receipt tab open. Use the generated order reference, never a standalone preflight link. Return the public hash to the same tab. Confirm one verified order, manually deliver the license once and record the hash in the transparency log without buyer details.

### Refund rehearsal

Pause fulfillment. Verify the original payer, both amounts and prior refund history against the original hash. Confirm the return address with the buyer through a private channel, especially for custodial wallets. Obtain separate seller and treasury approvals. Return 9.5 OGC from Publisher and 0.5 from the treasury via direct transfers without another split. Record each confirmed hash privately against the order, retry only an outstanding leg and mark the order refunded only after both reconcile. Publish a redacted summary. No automated refund or live rehearsal has run.

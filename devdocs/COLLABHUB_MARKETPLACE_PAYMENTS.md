# CollabHub Marketplace OGC Payment Readiness

Last updated: 2026-07-15

Purpose: define the smallest safe path for using OGC in CollabHub marketplace payments while keeping payroll, wage replacement, and private worker data out of the marketplace payment flow.

This is an implementation runbook, not legal, tax, payroll, sanctions, charitable-solicitation, or money-transmission advice.

## Operating Position

Use two separate flows:

| Flow | Use OGC Checkout? | Impact Split? | Notes |
| --- | --- | --- | --- |
| CollabHub marketplace purchase | Yes | Yes, 95% recipient / 5% impact treasury | Official marketplace payment, non-custodial, payer signs in their own wallet. |
| Sponsorship or campaign payment | Yes | Yes, if disclosed before payment | Use the same checkout with the appropriate official flow type. |
| Employee payroll | No | No | Keep ordinary fiat payroll intact. Use `devdocs/PAYROLL_PILOT_READINESS.md` for optional supplemental awards only. |
| Contractor invoice outside marketplace | Usually no | No unless approved as an official marketplace or sponsorship flow | Treat as ordinary invoice/compensation review first. |
| Grant or treasury disbursement | No | No | Direct treasury/grant payment with public logging after review. |

## Why Marketplace Is The First Payment Integration

The existing static checkout already supports `official_marketplace`, and CollabHub is a Django marketplace with existing Stripe checkout patterns. The safest first OGC integration is not a custodial wallet or backend payment processor. It is a non-custodial alternate payment link:

1. CollabHub calculates the order amount in OGC under a reviewed pilot rule.
2. CollabHub stores the seller or project recipient public Stellar `G...` address.
3. CollabHub generates an OGC checkout URL.
4. The buyer opens `https://www.opengreencoin.com/checkout.html?...`.
5. The buyer signs with Freighter or exports unsigned XDR.
6. CollabHub records the submitted Stellar transaction hash after manual or automated verification.

No CollabHub server should hold payer or recipient secret keys.

## Current Checkout Contract

Base URL:

```text
https://www.opengreencoin.com/checkout.html
```

Supported query parameters:

| Parameter | Required | Example | Notes |
| --- | --- | --- | --- |
| `recipient` | Yes | `G...` | Marketplace seller/project public Stellar account with an active OGC trustline. |
| `amount` | Yes | `10` | Gross OGC amount disclosed to payer. Current pilot max is 100 OGC. |
| `flow` | Yes | `official_marketplace` | Must be an included flow from `data/impact-policy.json`. |
| `reference` | Yes | `order-4f82b1` | Public-safe Stellar memo reference, max 20 characters. Map it to the private CollabHub order internally. |

Example:

```text
https://www.opengreencoin.com/checkout.html?recipient=G...&amount=10&flow=official_marketplace&reference=order-4f82b1
```

## Local Link Generator

Create a single payment link:

```bash
python3 tools/collabhub_payment_links.py \
  --request-id order-1001 \
  --listing-id forge-support \
  --recipient G...RECIPIENT \
  --gross-amount 10 \
  --online
```

Create links from a private CSV:

```bash
mkdir -p .ogcoin-collabhub
cp devdocs/COLLABHUB_PAYMENT_REQUEST_TEMPLATE.csv .ogcoin-collabhub/collabhub_payment_requests_2026-07.csv
python3 tools/collabhub_payment_links.py \
  --csv .ogcoin-collabhub/collabhub_payment_requests_2026-07.csv \
  --output .ogcoin-collabhub/collabhub_payment_links_2026-07.csv \
  --online
```

The generator validates public addresses, impact-policy limits, flow type, and public-safe references. With `--online`, it also checks the recipient and impact treasury OGC trustlines. It never signs, submits, creates XDR, reads secrets, or contacts CollabHub.

## CollabHub Data Fields

For a first Django implementation, add fields equivalent to:

| Field | Purpose |
| --- | --- |
| `ogc_enabled` | Seller/listing can receive OGC marketplace payments. |
| `ogc_recipient_address` | Seller/project public Stellar address only. |
| `ogc_trustline_checked_at` | Last local or automated trustline check. |
| `ogc_payment_reference` | 20-character public memo reference. |
| `ogc_checkout_url` | Generated non-custodial checkout URL. |
| `ogc_expected_gross` | Gross OGC amount shown to payer. |
| `ogc_expected_recipient_amount` | 95% recipient amount from policy. |
| `ogc_expected_impact_amount` | 5% treasury amount from policy. |
| `ogc_transaction_hash` | Submitted Stellar transaction hash after buyer completes payment. |
| `ogc_payment_status` | `draft`, `link_generated`, `submitted`, `verified`, `failed`, `refunded`, or `canceled`. |

Keep tax forms, payroll details, employee records, sanctions evidence, and private notes outside public OGC site files.

## Verification Requirements

Before marking a marketplace OGC payment as verified:

1. Transaction exists on Stellar Public Network.
2. Memo reference matches the CollabHub order reference.
3. Transaction has exactly the expected OGC payment operations:
   - recipient amount to the marketplace recipient;
   - impact contribution amount to the Open Source Impact Treasury.
4. Asset is `OGC` from issuer `GDSIFZE6L35WW2VMI2GDEA44HO34QNAAXTC473ZQDQZEUM2HGCC6GY57`.
5. Amounts match `data/impact-policy.json`.
6. Transaction succeeded and is not merely an unsigned XDR or wallet preview.
7. Any refund follows marketplace terms and separately handles both recipient and treasury portions.

## Payroll Boundary

Do not route payroll through CollabHub marketplace checkout.

For overseas employees or contractors, use the payroll pilot workflow only after counsel/payroll approval:

```bash
python3 tools/payroll_pilot_check.py .ogcoin-payroll/payroll_pilot_2026-07.csv
```

Payroll or compensation-adjacent OGC transfers need written consent, tax/local-law review, sanctions screening, USD valuation support, and ordinary fiat compensation preservation. The marketplace impact split is intentionally excluded for payroll.

## Immediate Next Steps

1. Pick one CollabHub test listing that can accept a small OGC marketplace payment.
2. Add a public Stellar recipient account and OGC trustline for that listing.
3. Generate a checkout link with `tools/collabhub_payment_links.py --online`.
4. Test a small payment with a known payer wallet.
5. Record the transaction hash privately in CollabHub.
6. Add a public-safe transparency record only after the payment is verified.
7. Keep payroll pilots separate until legal/payroll review is done.

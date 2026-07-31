# Operational Scripts

## Activate a Buildly marketplace wallet

Run from the repository root:

```bash
./scripts/activate-buildly-marketplace.sh
```

The default destination is the approved Publisher pilot replacement account and the default starting balance is `3 XLM`. To reuse the workflow for another approved account:

```bash
./scripts/activate-buildly-marketplace.sh G...DESTINATION 3
```

The source wallet must already exist on Stellar Mainnet, have enough spendable XLM, and be controlled by the entered seed. The seed is read through a hidden prompt, is never passed as a command-line argument, and is cleared when the process exits.

The script performs a dry review first and submits only after the operator types `ACTIVATE` exactly.

## Add the OGC trustline

After activation, run:

```bash
./scripts/add-buildly-ogc-trustline.sh
```

The script defaults to the Buildly marketplace wallet and a `1000 OGC` trust
limit. It verifies that the entered seed controls the expected wallet, performs
a dry review, and submits only after the operator types `TRUST OGC` exactly.

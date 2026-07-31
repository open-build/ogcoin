#!/usr/bin/env bash
# Reusable guarded activation flow for a Buildly Stellar marketplace wallet.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
ACTIVATION_TOOL="${PROJECT_ROOT}/tools/activate_stellar_account.py"

DEFAULT_DESTINATION="GCJ6SWTI46G2BEJ3LQ72WBPTEQJ3PI2AMUCC4DUSGVOLSQXC3TW6EY6A"
DEFAULT_AMOUNT="3"

usage() {
  cat <<'EOF'
Usage:
  scripts/activate-buildly-marketplace.sh [DESTINATION_G_ADDRESS] [XLM_AMOUNT]

Defaults:
  destination: GCJ6SWTI46G2BEJ3LQ72WBPTEQJ3PI2AMUCC4DUSGVOLSQXC3TW6EY6A
  amount:      3 XLM

The script:
  1. Prompts invisibly for a funded Stellar Mainnet source seed.
  2. Runs a dry review without submitting.
  3. Requires typing ACTIVATE before signing and submitting.
  4. Clears the seed from the process environment on exit.

Never pass an S... seed as a command-line argument.
EOF
}

if [[ "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then
  usage
  exit 0
fi

if [[ ! -f "${ACTIVATION_TOOL}" ]]; then
  echo "ERROR: activation tool not found: ${ACTIVATION_TOOL}" >&2
  exit 2
fi

destination="${1:-${DEFAULT_DESTINATION}}"
amount="${2:-${DEFAULT_AMOUNT}}"

if [[ ! -t 0 ]]; then
  echo "ERROR: an interactive terminal is required for the hidden seed prompt" >&2
  exit 2
fi

cleanup() {
  unset OGC_ACTIVATOR_SECRET
}
trap cleanup EXIT INT TERM

printf 'Funding wallet secret (input hidden): '
IFS= read -r -s OGC_ACTIVATOR_SECRET
printf '\n'
export OGC_ACTIVATOR_SECRET

echo
echo "Reviewing Stellar Mainnet activation without submitting..."
python3 "${ACTIVATION_TOOL}" \
  --destination "${destination}" \
  --amount "${amount}"

echo
printf 'Type ACTIVATE to sign and submit this Mainnet transaction: '
IFS= read -r confirmation
if [[ "${confirmation}" != "ACTIVATE" ]]; then
  echo "Cancelled. No transaction was submitted."
  exit 1
fi

python3 "${ACTIVATION_TOOL}" \
  --destination "${destination}" \
  --amount "${amount}" \
  --submit

echo
echo "Activation submitted. The funding seed has been cleared from this process."

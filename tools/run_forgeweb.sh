#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
# The shared ForgeWeb this site is checked out in (ForgeWeb/sites/<this repo>)
FORGEWEB_DIR="${FORGEWEB_DIR:-$(cd "$ROOT_DIR/../.." && pwd)}"

if [[ ! -d "$FORGEWEB_DIR/admin" ]]; then
  echo "ForgeWeb not found at $FORGEWEB_DIR. Check this repo out in ForgeWeb/sites/ or set FORGEWEB_DIR." >&2
  exit 1
fi

cd "$FORGEWEB_DIR"
exec python3 admin/file-api.py "$@"

#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
CURRENT="purchasing/6502_RevP_Order_and_Inventory.xlsx"
if [[ -f "$CURRENT" ]]; then
  if [[ -f purchasing/SHA256_2027-01-01.txt ]]; then (cd purchasing && sha256sum -c SHA256_2027-01-01.txt); fi
  cp "$CURRENT" "$ROOT/6502_RevP_Order_and_Inventory.xlsx"
  echo "Copied current J1-verified workbook to repository root."
else
  echo "Current workbook missing; falling back to legacy multipart archive."
  cat purchasing/6502_RevP_Order_and_Inventory.xlsx.xz.part* > /tmp/6502_RevP_Order_and_Inventory.xlsx.xz
  xz -t /tmp/6502_RevP_Order_and_Inventory.xlsx.xz
  xz -dc /tmp/6502_RevP_Order_and_Inventory.xlsx.xz > "$ROOT/6502_RevP_Order_and_Inventory.xlsx"
fi

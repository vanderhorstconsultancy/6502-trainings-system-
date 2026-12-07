#!/bin/sh
set -eu
cat purchasing/6502_RevP_Order_and_Inventory_2026-12-07.xlsx.xz.part* > /tmp/6502_RevP_Order_and_Inventory_2026-12-07.xlsx.xz
xz -t /tmp/6502_RevP_Order_and_Inventory_2026-12-07.xlsx.xz
xz -dc /tmp/6502_RevP_Order_and_Inventory_2026-12-07.xlsx.xz > 6502_RevP_Order_and_Inventory_2026-12-07.xlsx

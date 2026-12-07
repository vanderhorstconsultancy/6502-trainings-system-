#!/bin/sh
set -eu
cat purchasing/6502_RevP_Order_and_Inventory.xlsx.xz.part* > 6502_RevP_Order_and_Inventory.xlsx.xz
xz -t 6502_RevP_Order_and_Inventory.xlsx.xz
xz -dc 6502_RevP_Order_and_Inventory.xlsx.xz > 6502_RevP_Order_and_Inventory.xlsx
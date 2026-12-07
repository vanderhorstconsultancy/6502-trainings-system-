# Rev P purchasing files

The current workbook and CSVs are generated from the active root KiCad 10 schematic and cross-checked against the root PCB. The workbook backup is stored in two XZ parts as `6502_RevP_Order_and_Inventory_2026-12-07.xlsx.xz.part000` and `.part001`; reassemble with `reassemble_workbook_2026-12-07.sh` and verify against `SHA256_2026-12-07.txt`.

- `Inventory_Checklist.csv` — owned items and items to source.
- `Full_BOM_with_Sourcing.csv` — per-reference MPN, manufacturer, preferred supplier and ownership.
- `Mouser_Order_Search.csv` — grouped MPN/search list; stock and price are not live-verified.
- `Supplier_Order_List.csv` — grouped preferred-source order list.
- `Other_Suppliers_Order.csv` — 20 provisional MX2A-11NW switches, 20 keycaps, two ASA case shells, M3 inserts/screws, heatsink/mounting kit and 8 V adapter.

The user owns U1–U5 (CPU, SRAM, EEPROM, VIA, ACIA), Y1 1.8432 MHz oscillator, Y2 1.000 MHz oscillator and the 28-pin ZIF socket. R11 is the only purchase item without an exact MPN; select a 10 kΩ 1% axial THT resistor after checking body and lead pitch. The 20 Cherry MX2A-11NW switches remain provisional; confirm linear feel and 5-pin PCB version before buying. The 20 keycaps need a selected legend style and MX cross stem.

Power adapter recommendation: regulated 8 V DC, 1 A, 5.5 x 2.0 mm centre-positive; 9 V is a fallback. Confirm loaded output and voltage headroom after the series Schottky diode. Do not use 12 V as the default.

This is a sourcing list, not a live stock/price quote. The current JLCPCB pre-review reports 47/112 parts without LCSC/JLCPCB numbers; treat the PCB quote as bare-board fabrication, not turnkey assembly.

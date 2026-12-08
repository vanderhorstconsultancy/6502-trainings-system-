# Rev P purchasing files

The purchasing CSVs are maintained against the active root KiCad 10 design. The checked-in workbook/XZ backup is dated 7 December 2026 and is a historical snapshot; regenerate it after the next BOM/source update before treating it as the current order workbook. Its dated reassembly script and SHA file verify that archived snapshot only.

- `Inventory_Checklist.csv` — owned items and items to source.
- `Full_BOM_with_Sourcing.csv` — per-reference MPN, manufacturer, preferred supplier and ownership.
- `Mouser_Order_Search.csv` — grouped MPN/search list; stock and price are not live-verified.
- `Supplier_Order_List.csv` — grouped preferred-source order list.
- `Other_Suppliers_Order.csv` — 20 provisional MX2A-11NW switches, 20 keycaps, two ASA case shells, M3 inserts/screws, heatsink/mounting kit and adapter.

The user owns U1–U5 (CPU, SRAM, EEPROM, VIA, ACIA), Y1 1.8432 MHz oscillator, Y2 1.000 MHz oscillator and the 28-pin ZIF socket. R11 is the only purchase item without an exact MPN; select a 10 kΩ 1% axial THT resistor after checking body and lead pitch. The 20 Cherry MX2A-11NW switches remain provisional; confirm linear feel and 5-pin PCB version before buying. The keycap legends are confirmed: 0–9, A–F, R, G, S and X in the 4×5 order `0123 / 4567 / 89AB / CDEF / RGSX`. Buy ordinary 1U Cherry-MX-compatible cross-stem caps; no custom full-word function caps are required. Exact set/profile and supplier remain unselected.

Power adapter electrical target: regulated 8 V DC, 1 A, centre-positive, with a 5.5 mm outer / 2.00 mm inner barrel plug to match the CUI PJ-102A jack. A regulated 9 V unit is a fallback only after checking loaded output headroom and regulator dissipation. Do not assume a common 5.5×2.1 mm plug is compatible; do not use 12 V as the default. No exact adapter SKU is approved yet.

This is a sourcing list, not a live stock/price quote. The current JLCPCB pre-review reports 47/112 parts without LCSC/JLCPCB numbers; treat the PCB quote as bare-board fabrication, not turnkey assembly.

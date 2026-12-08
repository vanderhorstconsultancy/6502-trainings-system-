# Rev P purchasing files — 8 December 2026

The current 112-reference PCB BOM, inventory checklist, grouped Mouser search, preferred-source CSVs, specialist order list and Excel workbook were regenerated from the active schematic and checked against the active PCB.

- `6502_RevP_Order_and_Inventory.xlsx` — current workbook with PCB BOM, Mouser search, other suppliers, inventory checklist and order notes.
- `Full_BOM_with_Sourcing.csv` — 112 per-reference parts and sourcing fields.
- `Mouser_Order_Search.csv` and `Supplier_Order_List.csv` — grouped search/order lines; prices and stock are not live-verified.
- `Inventory_Checklist.csv` — user-owned and purchase items.
- `Other_Suppliers_Order.csv` — 20 provisional switches, 20 keycaps, case hardware, heatsink/mounting kit and DC adapter.

Confirmed keycap legends: `0 1 2 3 / 4 5 6 7 / 8 9 A B / C D E F / R G S X`. Use standard 1U MX-cross-stem caps; exact profile and supplier remain open. The adapter target is regulated 8 V DC, 1 A, centre-positive 5.5 × 2.00 mm plug; no exact SKU is approved. JLCPCB assembly is not turnkey: 47/112 parts have no LCSC/JLCPCB code.

The user accepts the 2.50 mm CAD heatsink clearance and modelled 5 V PDN concern for first-prototype evaluation. Measure temperature and 5 V ripple on the first board. No orders or paid print jobs have been placed.

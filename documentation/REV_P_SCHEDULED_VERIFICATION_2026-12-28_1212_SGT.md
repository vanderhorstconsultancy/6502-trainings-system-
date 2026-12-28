# Rev P scheduled verification — 28 December 2026, 12:12 SGT

## Active electrical source

Reopened PCBKit project [Single Board Rev P](https://pcbkit.io/p/pvooy7m2oxmlqdp6v) and read its saved status before testing.

- PCB SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- Schematic SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- DESIGN.md SHA-256: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`
- Native PCBKit check: **1 PCB error, 0 warnings**. Sole error: J1 PJ-202AH terminal/slot geometry; active drills remain undersized.
- Schematic electrical check: **0 errors, 0 warnings**.
- 68 parts-set coverage notices remain. They are not 68 confirmed procurement shortages.
- No active PCB, schematic or design source was changed.

## Purchasing workbook reconciliation — new progress

Cell-level comparison of the two main workbook families was completed using openpyxl:

- Earlier family: 31,057 bytes, four byte-identical copies.
- Later family: 33,430 bytes, four byte-identical copies.
- Current PCB BOM and Mouser Search sheets are identical.
- Inventory Check differs at D118/E118.
- Other Suppliers differs in 10 cells.
- Read Me has 22 additional cells in the later family.
- Assembly Socket BOM has two differences.

A separate versioned canonical planning workbook was created in the PCBKit project at:

`release/05_purchasing/6502_RevP_Order_and_Inventory_CANONICAL_2026-12-28_1212_SGT.xlsx`

SHA-256: `8b367f91e59845bce6c41812daa0b1061245239ce1bf7550fe1542450e0fa2aa`

The new copy retains the later family’s Yuzu/U5 sourcing and inventory notes, restores enclosure dimensions from the earlier family, updates the adapter from obsolete PJ-102A / 5.5 × 2.00 mm wording to PJ-202AH / 5.5 × 2.1 mm, and adds a Reconciliation Log sheet. Seven sheets reopen successfully; Current PCB BOM has 113 rows. No component quantities or ownership statuses were changed. Both source workbooks remain intact. This is a planning workbook, not an approved order pack.

## Fresh public sourcing

- **AMPUL AM4262:** current product page lists €5.86 excluding VAT and in stock. Nominal output 8 V DC / 1 A, centre-positive, 5.5 × 2.1 mm, 100–240 V AC input, 1 m cable, IP22. This is nominally compatible with PJ-202AH. Ripple/regulation tolerance and sufficient safety evidence are not published on the page; Singapore delivery/landed cost is not established. Keep a current-limited 8.0 V bench supply for first bring-up.
- **Same Sky PJ-202AH:** DigiKey Singapore lists S$1.18 ex-GST / S$1.2862 incl. GST at quantity one, 33,477 displayed stock, and 17-week standard lead time. The connector is a 5.5 × 2.1 mm mating jack with 2.0 mm actual centre pin. J1 remains mechanically blocked on the PCB.
- **Yuzu KAM:** official KAM profile page confirms uniform 9.05 mm height, PBT and MX cross-mount; custom KAM can be made to order. Current custom pricing is US$1.10/u below 45u, so 20 keys = US$22. Shipping page says US$15 to most destinations; exact Singapore checkout/import charges remain unverified. FAQ says custom sets from 10 keys while homepage says no minimums; 20 keys qualify either way. Artwork proof, photo approval and installed fit remain open.

## Enclosure / factory outputs

The dated enclosure output in project `pd3g6keqbojt7i36j` still matches active PCB hash and reports 28/28 CAD checks. The older default output is stale. Current output is PETG; physical fit/thermal qualification and PETG-vs-ASA decision remain open. The prior U10 model hotspot is 91.8 °C at 50 °C ambient, above the stated PETG 70 °C softening limit. The factory placement review still has 69 pass-through placements needing preview review. No manufacturing upload or printing occurred.

## Release disposition

**ENGINEERING CANDIDATE — FABRICATION HOLD.**

Outstanding gates: copper-aware J1 redesign and full DRC; KiCad configured-library DRC/ERC; Y2 physical marking and 1 MHz output verification; adapter ripple/regulation and Singapore delivery qualification; KAM artwork/photo/fit approval; 69 factory placement previews; enclosure thermal/physical test; final BOM/order/inventory cross-check. No orders, payments, supplier contact, factory upload, manufacturing submission or printing.

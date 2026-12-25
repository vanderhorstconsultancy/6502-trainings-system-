# Rev P J1 land-pattern recheck — 25 December 2026, 17:15 SGT

**Disposition: connector selected; land pattern not qualified. Fabrication remains HOLD.**

## Fresh checks
- GitHub main HEAD at start: 3adc42e88e303e4c61622ee4704f55e07400d57c.
- Active PCBKit project pvooy7m2oxmlqdp6v: PCBKit check returned 0 errors and four warnings, all intentional board-only H1–H4 mounting holes; schematic had no findings.
- J1 is Same Sky PJ-202AH, at (225,175) mm, rotation 180°. Pad 1 VIN_RAW, pad 2 GND, pad 3 unconnected.
- Existing local J1 pad centres correspond to the manufacturer layout's 6.0 mm upper-terminal spacing and 3.0/4.7 mm third-terminal offset.

## New mechanical finding
The official Same Sky PJ-202AH datasheet (revision 1.05, dated 24 July 2025) identifies a right-angle, through-hole, kinked-pin jack, 5 A / 24 V. Its recommended PCB layout shows terminal land dimensions 1.00 × 3.50 mm and 1.00 × 3.00 mm (two places). The active footprint instead has oval drills 1.6 × 1.0 mm for pads 1/2 and 1.0 × 1.6 mm for pad 3, with copper lands 2.6 × 2.0 mm (pads 1/2) and 2.0 × 2.6 mm (pad 3). Centre positions match, but terminal profile, slot dimensions and solder-land compatibility have not been established. Do not alter drills by inference; obtain the official CAD footprint or a physical sample and measure/test the kinked leads. The generic 3D model is not confirmed as exact PJ-202AH.

## Current sourcing snapshot
- DigiKey Singapore lists PJ-202AH at S$1.18 each (qty 1), S$1.001 each (qty 10), 33,040 shown in stock and 17-week standard lead time. VAT-inclusive displayed unit amounts: S$1.2862 and S$1.09109. These are volatile, unreserved observations.
- JLCPCB lists LCSC C7435395 at US$1.306 (qty 1), US$1.078 (qty 10), with 136 shown in stock.
- Complete adapter remains HOLD: regulated 8 V DC, at least 1 A, centre-positive, 5.5 × 2.1 mm plug required. No complete qualified SKU has been verified. Use current-limited 8.0 V bench supply for first bring-up.

## Remaining first-article gates
- Qualify J1 terminal/hole fit and exact 3D model.
- Review 74 of 116 factory placement rows; resolve H1–H4 factory BOM treatment and missing factory codes/stock flags.
- Confirm U5 socket physically; reconcile keycap legend proof and enclosure clearance.
- Rebase and rebuild enclosure against active PCB; reconcile binary purchasing workbook and inventory.
- Keep fabrication HOLD. No orders, payments or manufacturing submissions.

# Rev P isolated BOM-generator reconciliation — 30 December 2026, 17:18 SGT

## Scope and active baseline
Reopened PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v`, its saved status, the active schematic/PCB, current purchasing BOM and canonical seven-sheet workbook before testing.

- Active schematic SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- Active PCB SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- Existing purchasing BOM: 112 per-reference records.
- Canonical workbook SHA-256: `a6cf24071f627b45fcc96a3e250bc3d1717c82412e2c1217ed5631ea5b8bf59d`.

## Isolated generator test
A disposable copy of `scripts/design.py` and its local symbol-library dependencies was created in a temporary directory. Only that copy was corrected:
- J1 stale PJ-102A identity/footprint changed to Same Sky PJ-202AH and the active `parts:BarrelJack_Pin2mm_PJ-202AH` footprint identity. Net intent retained: pin 1 = VIN_RAW, pin 2 = GND, pin 3 = no-connect.
- SW21 corrected to pin 1 and pin 3 = RESET_N; pin 2 and pin 4 = GND, matching the active KiCad netlist.
- The stale SW21 explanatory note was corrected in the temporary copy.

The disposable `export_bom.py` completed: 81 grouped rows, 112 fitted references, 112 unique references, no duplicate references, and one no-MPN row (Y2, the user-owned 1.000 MHz oscillator).

## Comparison
The KiCad-exported active schematic netlist contains 112 unique component references. The corrected temporary BOM contains the same 112 references: no missing or extra references. A per-reference comparison against the existing `manufacturing/BOM.csv` found zero footprint or MPN mismatches across all 112 references.

This is not yet a drop-in replacement for the purchasing BOM. The temporary generator's J1 record omits the existing LCSC/JLCPCB C7435395 supplier mapping, and the current purchasing BOM carries ownership/status and notes columns that `export_bom.py` does not preserve. Therefore no canonical BOM, order list, inventory checklist or workbook was overwritten. Temporary files were removed.

## Current sourcing refresh
- AMPUL AM4262 is currently listed at €5.86 ex-VAT and in stock: 8 V DC / 1 A, centre-positive 5.5 × 2.1 mm plug, 1 m cable. It is dimensionally/polarity compatible with PJ-202AH. Loaded regulation/ripple, safety-document review and Singapore landed cost remain unverified. Use a current-limited 8.0 V bench supply for first bring-up. [Supplier listing](https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm).
- Yuzu FAQ confirms standard MX cross-mount compatibility, custom sets from 10 keys, up to 9 working days production and photo approval before shipment. The current custom pricing tier remains US$1.10 per 1U below 45U (20 keys = US$22 base); exact configured Singapore shipping/import cost and the 20-legend proof remain open. [FAQ](https://yuzukeycaps.com/faq) · [custom pricing](https://yuzukeycaps.com/custom-keycaps).
- Same Sky PJ-202AH remains selected. Its manufacturer-recommended plated slots remain unqualified on the active board; do not change J1 based on this generator test.

## Release disposition
Active schematic and PCB, footprints, BOM, procurement addendum, order list, inventory checklist, workbook, Gerbers, enclosure geometry and release outputs were not changed. No orders, payments, factory submissions or print jobs were made.

Next: review and apply the proven generator corrections to the tracked source only after preserving all purchasing metadata and supplier mappings; then run the comparison again. J1 mechanical slot/copper/mask qualification, VIN_PROTECTED current specification, component-card evidence, enclosure thermal/material validation and manufacturing-package reconciliation remain open.

**ENGINEERING CANDIDATE — FABRICATION HOLD.**

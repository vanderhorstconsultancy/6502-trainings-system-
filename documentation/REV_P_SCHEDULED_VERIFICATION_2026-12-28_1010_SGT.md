# Rev P scheduled verification — 28 December 2026, 10:10 SGT

## Scope and source identity

Reopened the PCBKit projects before making documentation changes:

- Electrical project: https://pcbkit.io/p/pvooy7m2oxmlqdp6v
- Enclosure project: https://pcbkit.io/p/pd3g6keqbojt7i36j

Active root source SHA-256 values:
- `board.kicad_pcb`: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- `DESIGN.md`: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`

No electrical source file was changed.

## Electrical checks

Fresh `pcbkit check board.kicad_pcb board.kicad_sch`:
- PCB: 1 error, 0 warnings.
- Sole error: J1 PJ-202AH terminal leads do not fit the current oval drills. Native checker reports lead 1 3.01 mm across corners versus 1.60 × 1.00 mm drill; leads 2 and 3 similarly exceed the current drills.
- Schematic: 0 electrical errors, 0 warnings.
- 68 component/MPN parts-set coverage notices remain; these are coverage notices, not schematic ERC errors.

The manufacturer's recommended elongated-slot footprint is not a safe drop-in. Earlier scratch-only substitution produced copper, solder-mask and clearance violations. Preserve the active board until a copper-aware redesign is completed and full DRC is clean.

## Manufacturing preflight

Fresh local, non-uploading `pcbkit factory board.kicad_pcb --through-hole --json`:
- 112 physical placements.
- 43 placements oriented to factory footprints.
- 69 placements need factory-preview review.
- H1–H4 mounting holes intentionally omitted from assembly placement/BOM.
- Preflight remains blocked by the J1 lead-hole error.
- Factory stock flags for R3 and DS1–DS8 are factory-library availability, not proof that distributor sourcing is impossible. Existing external distributor routes must be separately rechecked at checkout.

No factory quote, upload or submission was made.

## Enclosure

Read `enclosure/out_active_20261227/manifest.json` and `report.json` in the enclosure PCBKit project:
- Manifest board hash exactly matches active PCB SHA-256 above.
- CAD checks: 28 passed, 0 failed.
- PETG base print size: 245.8 × 205.8 × 14.1 mm.
- PETG top print size: 249.4 × 209.4 × 40.0 mm.
- Keycap room is based on standard 18 mm 1U envelopes with 1 mm clearance, not physical validation of the final custom keycaps.
- The previous U10 modelled hotspot is 91.8 °C at 50 °C ambient, above the manifest's PETG 70 °C softening limit.

These are CAD checks only. Physical fit, insert installation, connector insertion, keycap clearance and thermal testing remain open. Do not print until thermal/material risk is addressed.

## Current public sourcing evidence

### J1 — Same Sky PJ-202AH
Fresh DigiKey Singapore search result identifies:
- Mating standard: 5.5 mm OD / 2.1 mm ID.
- Actual centre contact pin: 2.0 mm.
- Right-angle through-hole, kinked pins.
- S$1.18 ex-GST / S$1.2862 incl GST at quantity 1; S$1.001 ex-GST at quantity 10.
- Snapshot: 33,477 in stock; standard lead time 17 weeks.

The manufacturer's datasheet is dated 24 July 2025. Price and stock are snapshots, not reserved inventory. This sourcing evidence does not clear the PCB footprint.

Sources:
- https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450
- https://www.sameskydevices.com/product/resource/pj-202ah.pdf

### Yuzu custom keycaps
Fresh official pages now make the minimum-order statement clear enough for planning:
- Homepage says custom keycaps have no minimums.
- FAQ explicitly says custom sets are made to order from 10 keys.
- The 20-key requirement therefore qualifies under either statement.
- Published tier below 45u is US$1.10/u; 20u arithmetic is US$22.
- Shipping page says US$15 to most destinations; indicative subtotal US$37 before any Singapore import charges. Exact configured Singapore checkout was not verified.
- Custom orders receive photo approval before shipping; production can take up to 9 working days.

The previous note that the FAQ did not substantiate a 10-key minimum was inaccurate and is corrected in the procurement addendum. Do not treat US$37 as a landed quote. Final 20 legends, KAM profile/MX stem, configured cart, artwork proof and installed clearance remain pending.

Sources:
- https://yuzukeycaps.com/custom-keycaps
- https://yuzukeycaps.com/faq
- https://yuzukeycaps.com/guides/orders/shipping

### Adapter
AMPUL AM4262 remains a nominal 8 V / 1 A centre-positive 5.5 × 2.1 mm candidate, but its price was not refreshed in this run. Ripple/regulation tolerance, safety/compliance evidence and Singapore landed cost remain unqualified. Keep a current-limited 8.0 V bench supply for first bring-up.

## Workbook and purchasing consistency

The current PCBKit sandbox Python environment does not have `openpyxl`. No workbook was decoded or modified. Do not choose among different workbook hashes by filename alone. Canonical workbook identification and cell-level reconciliation against BOM, supplier order list and inventory checklist remain open.

The procurement addendum was refreshed with:
- Correct Yuzu FAQ minimum statement and shipping distinction.
- Fresh PJ-202AH DigiKey price/stock snapshot.
- Explicit note that adapter and other supplier prices were not refreshed in this run.

## Release decision

**ENGINEERING CANDIDATE — FABRICATION HOLD.**

Required gates:
1. J1 copper-aware land/slot redesign and clean full DRC.
2. Configured KiCad library DRC/ERC sign-off.
3. Canonical workbook and BOM/order/inventory reconciliation.
4. Y2 physical marking and 1 MHz output verification.
5. Adapter electrical qualification and Singapore landed cost.
6. Final 20-key artwork/cart/photo proof and physical fit.
7. Review 69 factory placements.
8. Enclosure physical fit and thermal testing; resolve PETG versus ASA.
9. Refresh and verify the KiCad manufacturing archive.

No orders, payments, supplier contact, factory upload, manufacturing submission or printing occurred.

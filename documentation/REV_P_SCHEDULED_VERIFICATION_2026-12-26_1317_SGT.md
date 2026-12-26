# Rev P verification update — 26 December 2026, 13:17 SGT

**Disposition: FABRICATION HOLD.** No PCB, schematic, footprint, BOM quantity, enclosure geometry, purchasing workbook, Gerber, order, payment, factory upload or paid print was changed.

## Authoritative active PCBKit source
Project: `pvooy7m2oxmlqdp6v` (Single Board Rev P).
SHA-256 rechecked:
- PCB: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- Schematic: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- DESIGN: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`

Fresh native command `pcbkit check board.kicad_sch board.kicad_pcb --json --all`:
- 0 errors.
- 4 warnings, all intentional board-only mounting-hole footprints H1–H4.
- 68 schematic component MPNs are not represented in the local PCBKit parts set. This is a library/parts-set coverage gap; it is not a statement that all 68 are unobtainable.
- The previous 22 DRC / 23 ERC KiCad CLI library-link warning counts are from the earlier recorded KiCad run and were not rerun in this pass. Do not represent them as newly measured.

## J1 — current qualification status
Same Sky's 24 July 2025 PJ-202AH datasheet explicitly advertises separate 3D Model and PCB Footprint resources. The mechanical drawing recommends a three-terminal PCB layout and specifies a Ø2.0 mm centre pin; the current local footprint still has the previously recorded oval drill dimensions that do not match the elongated recommended slots. No manufacturer CAD file was downloaded or overlaid in this run, so the mechanical mismatch remains open and no drill edits are authorized.

Fresh public source refresh:
- DigiKey Singapore lists exact PJ-202AH, 33,040 shown in stock, S$1.18 each ex-GST at quantity 1, S$1.2862 with displayed GST, and 17-week manufacturer standard lead time. This is a distributor listing, not a delivery guarantee.
- Datasheet resource page: https://www.sameskydevices.com/product/resource/pj-202ah.pdf
- DigiKey listing, including EDA/CAD Models link: https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450
- SnapMagic also lists a CAD model entry, but it is not the manufacturer-native file: https://www.snapeda.com/parts/PJ-202AH/Same%20Sky/view-part/

## Enclosure and purchasing records
The separate enclosure PCBKit project `pd3g6keqbojt7i36j` remains blocked by source-hash mismatch: stored source snapshots `dff3cb57...` and `4eaaace2...` do not match the active PCB hash above. Existing STEP/STL outputs must not be treated as current. No regeneration was attempted against a stale board.
The active board's current root contains BOM, missing-MPN and procurement-addendum CSVs, but multiple historical workbook/order-list copies exist under old-disk/release trees. Their versions and contents have not been reconciled, so no purchasing workbook or order list was edited.

## Remaining release gates
1. Obtain the actual manufacturer PJ-202AH PCB footprint CAD from the datasheet/product resource or a physical sample; overlay pin centres, slot lengths/widths, pad numbering and copper clearances against the active footprint.
2. Reconcile the 68 missing parts-set MPN entries against distributor sources and factory/manual-assembly strategy.
3. Rebase enclosure from the exact active PCB and regenerate STEP/STL/3MF; then repeat clearance and thermal checks.
4. Reconcile current BOM, supplier order CSVs, inventory checklist and workbook versions.
5. Qualify adapter ripple/regulation and keycap artwork/stem/installed clearance.
6. Complete first-article 5 V ripple, regulator/case temperature, clock/UART, keypad/display and EEPROM tests.

First-prototype candidate only; not production approved. No irreversible external action was taken.
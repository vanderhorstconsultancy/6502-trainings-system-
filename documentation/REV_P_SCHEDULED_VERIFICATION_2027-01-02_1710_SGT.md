# Rev P scheduled verification — 2 January 2027, 17:10 SGT

## Source review

Reopened the active PCBKit Single Board Rev P project and GitHub `main` at the current head before checking outputs.

Active source SHA-256:
- PCB `board.kicad_pcb`: `2fcd7493a73f66b056b4a8533d7c3fd1c31d3c19a64379705928dbab45b43b92`
- Schematic `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- `DESIGN.md`: `1bfa577eeb32da6e957ad6269135affd5cb851862c93f89286f925083cdaa3ce`

No electrical source files were changed.

## Fresh electrical checks

- PCBKit native check: 0 errors, 2 warnings, no blocks.
- KiCad 10.0.9 error-level DRC with schematic parity: 0 violations, 0 unconnected pads, 0 footprint errors, 0 schematic-parity issues.
- KiCad ERC: 0 electrical errors, 23 warnings. The warnings are unresolved local `parts` footprint-library links; configure the custom library on the target workstation before treating this as a clean workstation sign-off.
- The VIN_PROTECTED continuous-current requirement is still unspecified, so input protection and current-dependent track qualification remain incomplete.

## Current factory output

`pcbkit factory board.kicad_pcb --status --json` reports `current` for the active board.

- Gerber ZIP: `build/factory/board/gerbers.zip`
- ZIP SHA-256: `cbbe713ac700a28a1e6c6a70acfad256c4a37b13dc44ad0f9395f1b1abca055c`
- ZIP integrity: passed; 12 Gerber/drill/job files.
- BOM: 112 component references in 81 grouped lines.
- Placement CSV: header only, zero placement rows. All 112 parts are through-hole and must be hand-soldered; this is not a PCBA-ready package.
- 45 individual component references have no factory assembly code (38 grouped BOM lines).
- The current catalogue report lists nine zero-stock references: R3 and DS1–DS8. This corrects the previous report's incomplete three-reference summary.

## Workbook reconciliation

Checked `release/05_purchasing/6502_RevP_Order_and_Inventory_CANONICAL_2027-01-01_J1_FIXED.xlsx` (seven sheets). Its Current PCB BOM has 112 per-reference rows, exactly covering the 112 active BOM references. Normalized comparison found no quantity or MPN mismatches. One J1 description differs only in spacing/wording; its MPN `PJ-202AH`, footprint and quantity agree. No workbook, BOM, order-list or inventory values were changed.

## Adapter and keycaps — current public lookup

- AMPUL AM4262 product page checked 2 January: €5.86 excluding VAT, listed in stock; 8 V DC / 1 A, centre-positive, 5.5 × 2.1 mm, 1 m cable, IP22. Nominal plug compatibility matches PJ-202AH. Loaded regulation, ripple/noise, relevant safety evidence and Singapore landed cost are not established. Keep initial bring-up on a current-limited 8.0 V bench supply. Source: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
- Yuzu custom keycaps page checked 2 January: US$1.10 per 1u below 45u; 20 keys = US$22 base. Shipping page says US$15 to most countries, with exact destination price at checkout; Singapore is usually under a week after dispatch. Custom production up to nine working days and photo approval apply. Exact 20-key artwork, KAM profile/stem/clearance and final Singapore checkout total remain unapproved. Sources: https://yuzukeycaps.com/custom-keycaps ; https://yuzukeycaps.com/guides/orders/shipping ; https://yuzukeycaps.com/faq

## Enclosure

The separate enclosure project's saved output report has 28 geometry checks marked OK and STEP/GLB outputs. This is geometry only, not a physical-fit or thermal pass. Its PETG process/material notes and the previously recorded 91.8 °C U10 hotspot at 50 °C ambient remain unresolved; do not print pending thermal validation and PETG/ASA documentation reconciliation.

## Disposition

**BARE-BOARD PROTOTYPE CANDIDATE — FULL ASSEMBLY AND ENCLOSURE HOLD.**

Open gates: define VIN_PROTECTED continuous current; resolve KiCad custom-library configuration; source/qualify the 45 factory-code gaps and nine zero-stock entries for hand assembly; qualify adapter output and landed cost; approve keycap artwork/fit; validate enclosure thermals and physical fit; prove the complete project total remains below S$250.

No BOM quantities, workbook cells, PCB, schematic or enclosure geometry were changed. No orders, payments, factory quote/upload/submission, supplier contact or printing occurred.

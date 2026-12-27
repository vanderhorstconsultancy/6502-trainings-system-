# Rev P scheduled verification — 27 December 2026, 23:12 SGT

## Starting state reviewed

- GitHub repository `vanderhorstconsultancy/6502-trainings-system-`, branch `main`; starting head `a200205f7dfa9967978827544ed4cb71a5db10f2`.
- Active electrical PCBKit project: `pvooy7m2oxmlqdp6v`; its saved goal and waiting status were read before checks.
- Separate enclosure project: `pd3g6keqbojt7i36j`; saved status and existing output directory were inspected.
- The GitHub release status, prior 22:19 audit, procurement addendum, full BOM and supplier order list were fetched before making any change.

## Active source verification

SHA-256 recomputed in the active PCBKit project:

- `board.kicad_pcb`: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- `DESIGN.md`: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`

Fresh `pcbkit check board.kicad_pcb board.kicad_sch --json --all` exited 1 because of one design error:

- PCB: 1 error, 0 warnings. Sole finding: J1 PJ-202AH lead fit. Current lead 1 is specified by the parts set as 3.50 × 1.00 mm, but active drill is 1.60 × 1.00 mm; leads 2 and 3 each require 3.00 × 1.00 mm but their active drills are 1.60 × 1.00 and 1.00 × 1.60 mm respectively.
- Schematic: 0 electrical errors, 0 warnings.
- 68 parts-set coverage notices remain; these are not additional PCB DRC errors.

No active schematic, PCB, footprint, BOM quantity, placement or Gerber was changed. The earlier scratch replacement of J1's reference footprint remains rejected because its DRC found hard copper, mask and hole-clearance faults.

## Fresh sourcing evidence

### Yuzu custom keycaps

The live official [Yuzu custom-keycap pricing page](https://yuzukeycaps.com/custom-keycaps), checked 27 Dec 2026, explicitly prices sets below 45u at US$1.10/u. Therefore 20 × 1u has a public unit-price basis of **US$22 before shipping/tax** (20 × US$1.10). The homepage's US$64 standard 65% price is for an 80u set, not this keypad. The exact builder configuration/cart, KAM availability for this custom layout, MX cross stem, proof, Singapore shipping and import charges still require confirmation. The addendum was corrected to distinguish the public per-unit calculation from a configured quote. The manufacturer says custom work is made to order and photo-approved before dispatch; production can take up to nine working days.

### AMPUL AM4262 adapter

The live [AMPUL AM4262 product page](https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm), checked 27 Dec 2026, displays EUR 5.86 excluding VAT and in-stock status. Published nominal data: 8 V DC, 1 A, 8 W, 5.5 × 2.1 mm, centre-positive, 100–240 V AC input, 1 m cable. The destination selector is country-dependent; no Singapore landed price was verified. No sufficient output regulation/ripple/noise specification or Singapore-relevant safety evidence was established. It remains a candidate, not an electrically qualified supply. First bring-up should continue to use a current-limited 8.0 V bench supply.

### J1

Same Sky PJ-202AH remains mechanically unqualified on the active footprint. Its lead-slot mismatch is the sole current native PCB design error. No replacement or routing change was promoted.

## Enclosure and manufacturing

The separate PETG enclosure project still contains base/top STEP and GLB, manifest, report, board-insert and heatsink-envelope visuals, and print outputs under `enclosure/out_active_20261227`. Its previously verified report states 28 checks passed and its manifest matches the active PCB hash. This is CAD-only evidence: physical fit, insert installation, connector/keycap clearance, strength and thermal testing remain open. The previously modelled U10 hotspot of 91.8 °C at 50 °C ambient remains a serious concern against the manifest's 70 °C PETG softening limit. Do not treat PETG as qualified.

The existing workbook was located in an older local archive, but this run did not decode or reconcile it. The GitHub workbook and its duplicate copies, BOM/order/inventory cross-file consistency, 69 placement previews, stale KiCad source archive, project-local library warnings and Y2 physical marking/output remain unresolved. No manufacturing archive or Gerber package was regenerated.

## GitHub change

Only `manufacturing/PROCUREMENT_ADDENDUM.csv` was changed, correcting the Yuzu pricing interpretation to US$1.10/u for fewer than 45u and US$22 arithmetic for 20 × 1u before shipping/tax. No BOM quantity, order quantity, switch, adapter qualification or keycap approval was changed.

## Disposition

**ENGINEERING CANDIDATE — FABRICATION HOLD.** The unresolved J1 plated-hole error blocks fabrication. Thermal, physical-fit, library configuration, sourcing and release-package reconciliation remain open. No purchase, payment, supplier contact, factory quote/upload, manufacturing submission or printing occurred.

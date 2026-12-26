# Rev P factory-package verification — 26 December 2026, 09:16 SGT

## Baseline and source identity

Reopened PCBKit project `pvooy7m2oxmlqdp6v` (Single Board Rev P) and enclosure project `pd3g6keqbojt7i36j`. GitHub `main` tree currently resolves to commit `55eb00a7161130d8c6faa0e80365359ebfe2fc2b`.

Authoritative source SHA-256:
- `board.kicad_pcb`: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`

No electrical source was edited.

## Fresh PCBKit semantic check

Command: `pcbkit check board.kicad_sch board.kicad_pcb --json --all`.

- 0 semantic errors.
- 4 warnings, exactly H1–H4: intentional board-only mounting-hole footprints absent from the schematic.
- The checker lists many active exact MPNs not represented in the PCBKit parts set. Examples include all eight SC56-11EWA displays, the 20 MX2A-11NW switches, the R65C02P3 CPU, SRAM, EEPROM, ACIA and many THT passives. This is a parts-set/library coverage limitation; it is not evidence that the parts cannot be bought from distributors.

## Local manufacturing-package test (no external upload)

Ran `pcbkit factory board.kicad_pcb` twice into temporary `/tmp` folders, once normally and once with `--through-hole`. No `--quote` was used; no Gerbers were sent to JLCPCB.

Both runs generated a local 2-layer Gerber/drill ZIP and a 112-reference / 81-kind BOM. Both were held because H1, H2, H3 and H4 are on the PCB but absent from the BOM.

- Default SMT-only package: 0 placement rows because the current design is predominantly through-hole.
- With `--through-hole`: 116 placement rows. Only 43 are turned and placed as the factory's own footprint geometry; 73 remain explicitly flagged for factory-preview inspection.
- The package reports zero available stock for R3 (LCSC C1371014) and DS1–DS8 (LCSC C6671987) at the factory. These are live factory-library results from this run, not general distributor availability.
- The BOM also lists many parts without LCSC numbers, including THT capacitors, TVS, F2, switches, CPU, memory, VIA, ACIA and oscillators. They must be treated as hand-solder / consigned / external-sourcing items unless a verified compatible factory part is added.
- The factory's own reading/limits were not checked because no quote or upload was requested. The local files are test outputs only and are not release files.

## Enclosure mismatch

Enclosure project's `board.kicad_pcb` SHA-256 remains `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`; its `active_board_RevP_2026-12-25.kicad_pcb` is `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`. Neither matches the authoritative PCB hash `b3192b4f...`. No enclosure STEP/STL/3MF output was regenerated or approved.

## Current public sourcing check

- element14 Singapore's SC56-11EWA page lists 430 stock and a 10+ tier of S$2.17 each; the 1+ tier is S$2.65. For the required eight displays, the 10+ tier is not applicable unless the user intentionally buys two spares. DigiKey Singapore's exact MPN page lists 9,748 stock at S$3.62 each before VAT. These are distributor leads, not JLCPCB stock. Do not substitute display MPNs.
- Yuzu's current custom-keycap page prices a 1U key at US$1.10 for sets under 45u; PBS adds US$0.10/u. Twenty keys therefore indicate US$22 Cherry or US$24 PBS before shipping/import fees. Its shipping page says US$15 to most destinations and Singapore is usually under a week, but exact checkout cost is not confirmed. Exact legends, profile, MX-stem compatibility, proof and case/adjacent-key clearance remain unapproved.
- AMPUL AM4262 remains only a dimensionally compatible adapter candidate per the earlier dated source record (8 V DC, 1 A, centre-positive, 5.5 × 2.1 mm). This run could not freshly retrieve its supplier page, so its price/stock is not re-certified here. Regulation, ripple and Singapore landed cost remain unverified. Continue current-limited 8.0 V bench-supply bring-up.

## Disposition

**FABRICATION HOLD.** No schematic/PCB geometry, BOM quantity, purchasing workbook, order list, inventory checklist, enclosure geometry, Gerber release or manufacturing submission was changed. Temporary manufacturing outputs were generated only under `/tmp`. No orders or payments.

Next gates: decide BOM treatment for H1–H4; resolve R3 and display factory stock/hand-solder plan; review all 73 flagged placements in a factory preview before any submission; configure local `parts` footprint library and complete target-workstation KiCad DRC/ERC; rebase enclosure to the exact authoritative PCB; qualify J1 against official CAD/physical sample; qualify adapter output and Singapore delivery; approve the 20-key artwork/fit; reconcile binary purchasing workbooks and inventory/order lists.

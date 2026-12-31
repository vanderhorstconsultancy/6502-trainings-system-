# Rev P scheduled recheck — 31 December 2026, 10:14 SGT

## Current PCBKit source and native verification

Reopened the active PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v`. The current root source hashes are:

- `board.kicad_pcb`: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`

Fresh native command: `pcbkit check board.kicad_sch board.kicad_pcb --json --all`.

- PCB: 1 hard error, 0 warnings.
- Schematic: 0 errors, 0 warnings.
- PCB coverage: one complete group, two skipped unresolved, one partial unresolved, and 68 component-card/proximity evidence items unresolved.
- Schematic coverage: one complete group, four skipped unresolved, 74 component-card evidence items and 14 supply-rating items unresolved.
- The only current hard finding is J1 `footprint_holes`: the PJ-202AH lead geometry does not fit the current `BarrelJack_Pin2mm_PJ-202AH` drill slots. The checker suggests `pcbkit:BarrelJack_CUI_PJ-202AH_Horizontal`, but that footprint is not present in the active project tree or the searched local PCBKit footprint files. No geometry edit was made.
- `.pcbkit/analysis.yaml` still describes a 9 V / 0.311 A analysis scenario. This is not a continuous-current rating for VIN_PROTECTED. The documented 0.400 A value remains only an initial bench-test ceiling.

The current manufacturing folder contains BOM, procurement addendum, pick-and-place files and release status, but no current factory Gerber package was identified at the root. Historical audit folders and old manufacturing exports are not treated as release outputs. The canonical workbook exists at `release/05_purchasing/6502_RevP_Order_and_Inventory_CANONICAL_2026-12-28_1212_SGT.xlsx`; it was not modified.

## Current public sourcing observations — 31 December 2026

### J1 — Same Sky PJ-202AH

DigiKey Singapore listing: S$1.18 ex-GST for quantity one (S$1.2862 incl. GST), displayed stock 33,477, and 17-week standard manufacturer lead time. This is a live listing snapshot, not reserved stock or a quote. Manufacturer drawing remains the mechanical authority. Do not adopt the current footprint or enlarge holes without pad, copper, solder-mask, edge and assembly checks.

### Adapter — AMPUL AM4262

The current supplier page shows €5.86 ex-VAT, in stock, 8 V DC / 1 A / 8 W, centre-positive, 5.5 × 2.1 mm, 1 m cable, IP22. The page displays shipping from €2.05 to a pickup point and from €3.69 to an address for its displayed local delivery context; those prices are not a Singapore quote. Singapore landed cost, loaded regulation/ripple, safety-document suitability and physical plug fit remain unqualified. Keep this as a candidate only; initial bring-up should use the current-limited regulated bench supply specified by the project.

### Custom keycaps — Yuzu

The current official custom page prices sets under 45u at US$1.10/u. Twenty 1u keys therefore have a US$22 base estimate. The official shipping page says US$15 to most destinations, and Singapore is usually under a week after dispatch; production takes up to nine working days and the maker sends a photo for approval before dispatch. Import fees for countries outside the listed prepaid-duty destinations depend on local rules and are paid by the customer. KAM profile is available. The 20 legends remain 0–9, A–F, R, G, S and X. No artwork proof or physical installed-clearance test exists, so this is still a candidate, not an approved purchase.

## Disposition

**ENGINEERING CANDIDATE — FABRICATION HOLD.**

No PCB, schematic, footprint, BOM, order list, inventory quantity, workbook, Gerber, enclosure geometry or release approval was changed. No purchase, payment, supplier contact, factory submission or print job was made.

Next engineering actions:
1. Obtain or author a manufacturer-CAD-backed J1 footprint and verify pin numbering/net assignment, local copper and mask clearances, board edge and assembly envelope before adoption.
2. Establish a defensible continuous design-current requirement for VIN_PROTECTED and complete track/thermal qualification.
3. Close component-card and supply-rating evidence gaps.
4. Tie enclosure exports to the exact source hashes and resolve U10 thermal/material risk.
5. Qualify the adapter electrically and obtain a Singapore landed quote; complete keycap artwork and physical clearance approval.

## Sources

- Same Sky [PJ-202AH datasheet](https://www.sameskydevices.com/product/resource/pj-202ah.pdf)
- DigiKey Singapore [PJ-202AH listing](https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450)
- AMPUL [AM4262 8 V / 1 A adapter](https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm)
- Yuzu [custom keycap pricing and process](https://yuzukeycaps.com/custom-keycaps)
- Yuzu [shipping, Singapore delivery and import-fee guidance](https://yuzukeycaps.com/guides/orders/shipping)

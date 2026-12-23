# Rev P scheduled verification — 23 December 2026, 08:14 SGT

## Scope and source of truth

Reopened GitHub `main`, PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v`, and the separate enclosure project `pd3g6keqbojt7i36j` before making changes. GitHub main HEAD at start: `da964309ff6d9aa46b08b84a3a257182ff58791e`.

The authoritative PCBKit source hashes were freshly recomputed:
- `board.kicad_sch`: `40632c665f4bc92237eb83cdf769eede6056d788be1c8366f0e028274ecebfda`
- `board.kicad_pcb`: `ff1c486d436f16d77287ca84c054532d1a3a3a195b5a8e90773e12478d56a5d7`
- `DESIGN.md`: `384e9e6ec9248b54b497defa812f35fa64ce5416abbc1086e61172a76bf43222`

The board and schematic hashes are unchanged from the 23 Dec 06:19 cleanup record. Native explicit check of the root board and schematic again reports **3 errors and 4 warnings**. Remaining errors are two SW21 joined-contact schematic errors and one SW21 footprint-land mapping error. Remaining warnings are the four H1–H4 board-only mounting holes. The eleven stacked-track warnings remain cleared. No electrical or PCB geometry edits were made.

## New enclosure-source reconciliation

A direct SHA-256 comparison establishes that the separate PCBKit enclosure project's `board.kicad_pcb` is byte-for-byte identical to the authoritative active board:
`ff1c486d436f16d77287ca84c054532d1a3a3a195b5a8e90773e12478d56a5d7`.

Its schematic is not identical:
`fa03841cb660ebbfe56d6220f3287d30bc4998961af4bae1a659331967e943a8`
versus authoritative
`40632c665f4bc92237eb83cdf769eede6056d788be1c8366f0e028274ecebfda`.

This narrows the rebase work: the saved case board source already matches the current post-cleanup PCB, but the case project's schematic/design context and enclosure build outputs still need reconciliation. The saved enclosure manifest is explicitly PETG, not ASA; the 28-check report is an old saved build, not a current ASA sign-off. Attempting to rerun `enclosure/enclosure.py` failed because the sandbox does not have the Python `OCP` module (`ModuleNotFoundError`). No CAD outputs were regenerated and no material designation was changed. Restore the CAD dependency, reconcile the schematic, then rebuild and rerun mechanical and thermal checks before any print.

## Sourcing refresh

- element14 Singapore currently presents exact MPN Kingbright SC56-11EWA, common-cathode 0.56-inch THT display, with 430 listed in stock. Listed unit price: S$2.650 ex-GST / S$2.8885 incl-GST at quantity 1; quantity-10 tier S$2.170 ex-GST / S$2.3653 incl-GST. Eight at the single-unit tier are S$23.108 incl-GST before delivery. This is a manual-sourcing lead; it does not imply JLCPCB assembly availability. Source: https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441
- DigiKey Singapore's exact SC56-11EWA listing shows 9,748 stock at S$3.62 ex-VAT; Mouser Singapore shows 1,220 at S$3.45. These remain higher-price alternatives in the current result snapshot. Sources: https://www.digikey.sg/en/products/detail/kingbright/SC56-11EWA/2163728 and https://www.mouser.sg/en/ProductDetail/Kingbright/SC56-11EWA
- A fresh Singapore adapter search found no qualified complete regulated 8 V DC, at least 1 A, centre-positive supply with the exact 5.5 mm OD / 2.00 mm ID mating plug for CUI PJ-102A. The Soundteoh SPS-EU8 multi-voltage unit is S$20.40 and lists 3/5/6/9/12/15 V, not 8 V; its search result also does not prove the exact 2.00 mm plug. It is not approved. RS and Robot R Us listings surfaced 2.1 mm plugs and/or wrong voltage; reject. Sources: https://soundteoh.sg/collections/ac-dc-adaptor/products/universal-stabilized-ac-dc-adaptor-1 ; https://sg.rs-online.com/web/p/ac-dc-adapters/1242189 ; https://robot-r-us.com.sg/p/9v-1a-ac-dc-power-adapter-with-barrel-connector
- Yuzu KAM remains the preferred custom 20 × 1U MX-cross candidate at the previously verified indicative US$22 plus typical US$15 shipping. Exact Singapore checkout charges, artwork proof and installed clearance are still unapproved. No keycap order or BOM substitution.

## Disposition and changes

- Fabrication remains **HOLD — first-prototype candidate only**.
- SW21 needs physical terminal-side orientation and continuity evidence before a coordinated symbol/net/footprint/pad/copper correction.
- H1–H4 require explicit BOM/footprint classification and factory-preview treatment.
- The current PCB binary archive, checksum register and dependent manufacturing outputs must be refreshed from the post-cleanup PCB before use.
- The case generator dependency and ASA rebase remain blocked.
- The exact adapter is not required for initial bench bring-up because the owner previously selected a current-limited 8.0 V bench supply for the unchanged 7805 design.
- No BOM quantities, supplier order quantities, inventory ownership, workbook, electrical source, manufacturing package, or enclosure geometry were changed. No purchase, payment, fabrication submission, quote upload or paid print was made.

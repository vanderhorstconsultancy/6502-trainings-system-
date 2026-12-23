# Rev P scheduled verification — 24 December 2026, 03:12 SGT

## Authoritative project and repository state
- Reopened PCBKit project `pvooy7m2oxmlqdp6v` (Single Board Rev P); sandbox was restored from saved project state.
- Re-read GitHub `main`. HEAD at start of this run: `e8babdaaed4d22056bff1549a142b01731af4121` (docs-only release-status refresh).
- Active root files: `board.kicad_pcb`, `board.kicad_sch`, `board.kicad_pro`.
- SHA-256 PCB: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`.
- SHA-256 schematic: `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`.

## Fresh native checks
- `pcbkit check board.kicad_sch board.kicad_pcb --json --all`: **0 errors, 4 warnings**. All four are board-only mounting footprints H1–H4 absent from schematic. No SW21 joined-contact or footprint-land errors remain.
- KiCad CLI DRC completed successfully: **0 unconnected pads, 0 footprint errors**, and 22 `lib_footprint_issues` warnings because custom footprint library `parts` is not registered in the current KiCad configuration.
- KiCad CLI ERC completed successfully: **0 errors, 23 footprint_link_issues warnings**, all caused by the same unregistered custom `parts` library.
- SW21 remains the four-pad external reset landing: pads 1 and 3 = RESET_N; pads 2 and 4 = GND. Do not remove the footprint or merge the external switch pads.
- The 0.25 mm project clearance requirement remains in force. These CLI reports are not fabricator DFM approval or physical validation.
- PCBKit's electrical part-set check lists many MPNs absent from its local part set, including passive parts, eight SC56-11EWA displays, 20 MX2A-11NW switches, major ICs, connectors and oscillators. This is a component-library/sourcing qualification gap even though semantic errors are zero; do not infer turnkey assembly readiness.

## Enclosure and manufacturing
- The separate case project was previously found to contain board copies at SHA-256 `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`, which does not match the active PCB above. Its historical geometry report cannot qualify the case against this active board.
- The case environment lacks OCP/CadQuery; no current STEP/STL rebuild was attempted or claimed.
- Historical factory placement review has 74 of 116 entries flagged for visual review; H1–H4 need an explicit mechanical-only BOM treatment. Do not use historical Gerber/position files as a release package without regenerating and reviewing them against this exact board hash.

## Current public adapter check
A fresh Singapore search again found near-matches only:
- Robot R Us 9 V / 1 A supply at S$9.80 has a centre-positive 5.5 × 2.1 mm plug, not the required 5.5 × 2.00 mm; reject for the PJ-102A input. [Listing](https://robot-r-us.com.sg/p/9v-1a-ac-dc-power-adapter-with-barrel-connector)
- Unicell 9 V AC/AC at S$16.64 has a 5.5 × 2.5 mm connector and AC output, so it is unsuitable. [Listing](https://www.battery.com.sg/product/ac-9v-1a-ac-ac-adapter-voltage-converter)
- No exact regulated 8 V DC, at least 1 A, centre-positive 5.5 × 2.00 mm adapter SKU was verified. Keep using a current-limited bench supply for bring-up. Do not alter the jack or accept 2.1/2.5 mm plugs as substitutes.

## Decisions and disposition
- Retain KAM as a preferred custom 1U keycap profile candidate only. Exact legends proof, actual checkout/shipping to Singapore, installed stem/plate clearance and enclosure roof clearance remain to be approved. Existing key legend set remains 0–F plus R/G/S/X.
- No changes to PCB, schematic, Gerbers, BOM quantities, order lists, inventory checklist, purchasing workbook or enclosure outputs.
- No orders, payments, quote uploads or fabrication submissions.
- **HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**

## Next work
1. Package and register the custom `parts` KiCad libraries portably, then rerun DRC/ERC.
2. Add H1–H4 to a deliberate mechanical-only manufacturing/BOM representation without treating them as electrical parts.
3. Regenerate and visually inspect factory BOM, placements and Gerbers from the active board hash; review the 74 flagged placements.
4. Rebase the enclosure source on the active board and restore a reproducible CAD dependency environment before generating STEP/STL.
5. Continue exact adapter qualification and obtain the custom keycap proof/fit checks.
6. Reconcile the workbook and inventory only after the preceding part/assembly decisions are verified.

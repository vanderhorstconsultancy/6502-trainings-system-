# Rev P active-source and BOM-generator audit — 30 December 2026, 15:16 SGT

## Scope and source identity

Reopened PCBKit project `pvooy7m2oxmlqdp6v` (Single Board Rev P) and reviewed its current root files before making any changes. The authoritative active files remain:

- `board.kicad_sch` SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- `board.kicad_pcb` SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- `DESIGN.md` SHA-256: `036c46386195f6e0afb2dc232386fb27476c93253f3a159695f1c8ee35f003a6`

No active hardware or purchasing file was modified.

## Fresh native PCBKit check

Ran `pcbkit check board.kicad_sch board.kicad_pcb --json --all` on the current root:

- Active PCB: **1 hard error**, 0 warnings. J1 (Same Sky PJ-202AH) lead slots are undersized. The checker specifies the canonical set footprint `pcbkit:BarrelJack_CUI_PJ-202AH_Horizontal`.
- Active schematic: **0 semantic errors**, 0 warnings.
- PCB DRC coverage: 41/41 enabled checks evaluated.
- VIN_PROTECTED track-width check remains partial because its design current is unspecified.
- 68 component-card proximity checks remain unresolved due to missing component cards.

The reported J1 geometry is explicit: lead 1 requires 3.50 × 1.00 mm; leads 2 and 3 require 3.00 × 1.00 mm. The active footprint has 1.60 × 1.00 mm slots. Do not edit the active board by guess; obtain manufacturer-native CAD or a physical sample and qualify the replacement on a separate board, including copper, mask, clearance and full-board DRC.

## Important correction: SW21/BOM generator is stale

Inspection of `scripts/design.py` found it is not synchronized with the active KiCad schematic:

- Its J1 model still describes obsolete PJ-102A and the old footprint.
- Its SW21 model assigns pins 1/2 to RESET_N and 3/4 to GND.
- The active schematic itself passes the native semantic check with zero errors; therefore the previously reported SW21 conflict is a **generator-model discrepancy**, not a current active-schematic error.

`scripts/export_bom.py` imports this stale `design.py` model and writes directly to `manufacturing/BOM.csv`. Running it now would overwrite the extant purchasing BOM with stale connector and switch model data. It was not run. BOM, BOM-missing-MPN file, procurement addendum, order lists, inventory checklist and Excel workbook were preserved.

Next engineering step: reconcile the generator's part identities, footprints, pin maps and metadata against the active schematic and PCB in an isolated copy. Only after a row-by-row comparison and reproducible export should the canonical BOM be regenerated. SW21 must be compared by actual symbol pin numbers, footprint pads and connected nets; do not assume the model's mapping is correct.

## Current sourcing refresh

- Yuzu's official custom-keycap page was checked on 30 Dec 2026. The current tier is US$1.10 per unit below 45u; 20 custom 1u keys therefore calculate to **US$22 base**. Shipping is not included and remains checkout-dependent. KAM/MX fit, exact legends, photo proof and installed clearance remain to be approved. Sources: https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/faq.
- AMPUL AM4262 remains the nominal adapter candidate already recorded in `manufacturing/PROCUREMENT_ADDENDUM.csv`: 8 V DC, 1 A, centre-positive, 5.5 × 2.1 mm plug, €5.86 ex-VAT at the last recorded supplier lookup. This run did not independently requalify loaded regulation, ripple/noise, safety documentation or Singapore landed cost. Keep first bring-up on a current-limited bench supply.

## Enclosure and release

The separate enclosure project still has the recorded U10 thermal concern (91.8 °C modelled hotspot against the 70 °C PETG reference) and must not be printed until the case is rebased to the current board and thermal/material assumptions are resolved. Manufacturing outputs and workbook copies remain unreconciled against a verified active release.

**Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.** No purchases, payments, manufacturing submissions, paid print jobs, BOM regeneration or hardware changes were made.

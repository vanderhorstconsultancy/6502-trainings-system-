# Rev P active-root verification — 22 Dec 2026, 11:12 SGT

## Scope and identity
- Repository: `vanderhorstconsultancy/6502-trainings-system-`, branch `main`.
- GitHub HEAD before this audit: `032bf9938dce1f7896a061af576419c81dad0d77`.
- PCBKit active project: `pvooy7m2oxmlqdp6v` — “6502 Hexadecimal Microcomputer Trainer — Single Board Rev P”.
- Reopened the saved PCBKit sandbox and checked the configured root files `board.kicad_sch` and `board.kicad_pcb`. No design files were edited.

## Fresh native electrical and parity checks
- `pcbkit check board.kicad_sch board.kicad_pcb --json --all`: **3 errors, 15 warnings**.
- Schematic errors:
  - SW21 pins 1 and 3 are internally joined in the B3F-1000 card but the schematic puts pin 1 on RESET_N and pin 3 on GND.
  - SW21 pins 2 and 4 are internally joined but the schematic puts pin 2 on RESET_N and pin 4 on GND.
- PCB error: custom `parts:PB_OMRON_B3F-1000` has pad 2/3 positions interchanged relative to the canonical `pcbkit:SW_PUSH_6mm_H4.3mm_PlungerNatural` land pattern. PCBKit recommends using the canonical footprint; schematic pin grouping must be corrected at the same time.
- Four parity warnings are PCB-only mounting-hole footprints H1–H4. Their intended mechanical-only status needs explicit documentation or schematic/BOM treatment before factory package release.
- Eleven stacked-track warnings remain.
- KiCad CLI independently reports ERC **0 errors / 23 warnings** and DRC **0 unconnected pads / 0 footprint errors / 22 warnings**. The warnings are project-local `parts` library configuration warnings; several checks are ignored by the report. These KiCad counts do not override PCBKit's component-aware joined-pin and footprint-parity findings.

## Manufacturing export check (local only; nothing sent to a manufacturer)
- `pcbkit bom`: 112 component instances, 81 grouped BOM lines.
- Default `pcbkit positions`: 0 rows because the current board is predominantly through-hole.
- `pcbkit positions --through-hole`: 116 rows. The exporter reports 42 positions rotated/placed using factory footprint mappings and 74 placements left as native footprint positions for factory-preview review. SW21 is specifically flagged because pin-1 orientation is not known.
- `pcbkit factory` generated local Gerber/drill ZIP, BOM and placement files, then exited blocked:
  1. SW21 footprint-land error.
  2. H1, H2, H3, H4 exist on PCB but not in BOM.
  3. Many components have no LCSC number, and some listed JLCPCB parts are out of stock.
- No JLCPCB quote or upload was requested. No order, payment, fabrication submission or irreversible action occurred.

## Current sourcing evidence
- **B3F-1000 switch:** Element14 Singapore currently lists S$0.4327 each including GST at 10+, minimum/multiple 10, and 9,737 stock shown (880 indicated for next-business-day SG delivery; 14-week manufacturer standard lead time also shown). Listing: https://sg.element14.com/aratas/b3f-1000/switch-spno-0-05a-24v-tht-0-98n/dp/176432
- **B32-1000 reset cap:** RS Singapore lists a pack of five at S$2.70 including GST and in stock. Listing: https://sg.rs-online.com/web/p/tactile-switch-caps/7944036
- **20 keypad keycaps:** Yuzu's current custom pricing is US$1.10 per 1u for sets under 45u; 20u arithmetic is US$22. Standard international shipping is US$15 to most destinations, but exact country price is calculated at checkout. Production can take up to 9 working days; Singapore delivery is usually under a week after dispatch. Final 20-legend artwork proof, MX stem/profile proof and Singapore checkout/import cost remain open. Sources: https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/guides/orders/shipping
- **External adapter:** no qualified exact adapter found. Required specification remains regulated 8.0 V DC preferred, >=1 A, centre-positive, 5.5 mm OD x 2.00 mm ID to mate with PJ-102A. Fresh search results include 8 V/2 A with 5.5 x 2.1 mm and local 9 V/1 A with 5.5 x 2.5 mm; both are incompatible and rejected. Continue current-limited bench supply for initial bring-up. PJ-102A datasheet: https://www.cui.com/product/resource/pj-102a.pdf

## Disposition and next work
- **Do not submit the current factory package.** SW21 electrical contact mapping and footprint parity are release blockers; H1–H4 need mechanical-only BOM disposition; placement/orientation and stock/missing-LCSC issues remain.
- Next: reconcile SW21 symbol pin grouping, physical footprint orientation and routed pads together; rerun PCBKit full check and KiCad ERC/DRC; resolve H1–H4; then regenerate BOM/placements and inspect factory preview.
- The enclosure must be checked against the active root board and ASA source; do not substitute the older PETG case. Modelled thermal/PDN risks remain unverified physically.
- Keep BOM, order lists, inventory checklist and workbook unchanged until electrical corrections and component selections are verified. No purchasing or fabrication is approved by this audit.
- Status: first-prototype engineering candidate only; **not manufacturing-approved**.

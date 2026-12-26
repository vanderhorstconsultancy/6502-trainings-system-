# Rev P scheduled verification — 26 December 2026, 19:15 SGT

## Authoritative PCBKit source and fresh native check

Reopened PCBKit project `pvooy7m2oxmlqdp6v` (Single Board Rev P). Current root SHA-256:
- `board.kicad_pcb`: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- `DESIGN.md`: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`

Fresh `pcbkit check board.kicad_sch board.kicad_pcb --json --all`: **0 errors, 4 warnings**. All four are extra board footprints H1–H4 at the four mounting-hole positions. No new semantic error was reported.

The same check lists **68 not-in-local-parts-set notices**. These are not electrical errors and do not mean 68 parts are unpurchasable. The notices include 20 Cherry MX2A-11NW switches, eight Kingbright SC56-11EWA displays, ICs, capacitors and protection parts. Y2 is explicitly listed as having no MPN/LCSC field; prior design notes classify it as the user-owned 1.000 MHz oscillator, so it should not be counted as an unfilled purchase item. The separate `manufacturing/BOM_missing_MPN.csv` is header-only and therefore does not represent this local parts-set coverage test. Keep the two checks distinct.

Active source hashes match the latest documented GitHub/PCBKit baseline. No electrical source file was changed. KiCad CLI DRC/ERC was not rerun in this pass; the latest recorded CLI baseline remains 22 local custom-footprint-library configuration warnings and 23 local footprint-link warnings, with zero unconnected pads/footprint errors and zero ERC errors. Configure the `parts` library and rerun on the target workstation before sign-off.

## Enclosure remains a separate stale artefact

PCBKit enclosure project `pd3g6keqbojt7i36j` has a saved manifest with PETG material and a different board source hash (`dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f)); it does not match the active PCB above. Its saved 28/28 geometry result applies only to that older copy. Its model reports U10 board hotspot 91.8 °C against an 85 °C reference, heatsink envelope 90 °C and PETG base 63 °C against a 70 °C reference. These are simulation outputs, not measurements. Existing STEP/STL/3MF files are not approved for printing. Rebase on the exact active PCB and rerun mechanical and thermal checks.

## Current public sourcing refresh

- **J1:** DigiKey Singapore's [Same Sky PJ-202AH listing](https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450) currently shows SGD 1.18 at quantity 1 (SGD 1.2862 with displayed GST), 33,477 listed in stock and 17-week manufacturer standard lead time. The manufacturer mating standard is 5.5 mm OD / 2.1 mm ID. This does not resolve the active footprint's plated-slot/land-pattern mismatch; obtain manufacturer CAD or a physical sample before PCB release.
- **Adapter:** [AMPUL AM4262](https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm) is dimensionally compatible with PJ-202AH: 8 V DC, 1 A, centre-positive, 5.5 × 2.1 mm plug. Public product details do not specify output tolerance or ripple/noise sufficiently for qualification, and Singapore landed delivery/safety evidence remains open. Candidate only. Keep first bring-up on a current-limited 8.0 V bench supply.
- **Keycaps:** [Yuzu custom keycaps](https://yuzukeycaps.com/custom-keycaps) lists US$1.10 per 1u for sets below 45u; 20 × 1u therefore indicates US$22 base. Its [shipping policy](https://yuzukeycaps.com/guides/orders/shipping) says US$15 to most destinations and Singapore usually under a week after dispatch, while exact checkout shipping is destination-dependent. KAM remains a profile preference, not an approved mechanical fit. Exact legends, artwork/photo proof, MX stem fit and installed clearance remain open.

## Procurement and release consistency

The active project has a 112-data-row `manufacturing/BOM.csv` and a five-row `manufacturing/PROCUREMENT_ADDENDUM.csv`. The GitHub addendum already records AMPUL AM4262 as a candidate, J1 as HOLD for footprint qualification, and Yuzu as provisional. No BOM quantities or supplier quantities were changed.

No current workbook exists in the active PCBKit project root. Multiple dated workbook copies remain under archived project folders; the canonical editable workbook and the supplier/inventory copies have not been reconciled against current J1/U5 records. Do not use an unreconciled workbook as an order pack.

## Disposition

**FABRICATION HOLD — first-prototype engineering candidate only; not production-approved.**

Outstanding release gates: J1 official CAD/physical plated-slot qualification; local parts-set mapping and library configuration; fresh target-workstation KiCad DRC/ERC; enclosure rebase and thermal re-evaluation; factory placement/CAM preview; canonical workbook/order/inventory reconciliation; adapter electrical/safety/landed-cost qualification; keycap proof and mechanical clearance; and physical first-article power, thermal, clock/UART, keypad/display and EEPROM tests.

No PCB/schematic changes, BOM quantity changes, workbook edits, Gerber promotion, enclosure regeneration, purchases, payments, factory uploads or paid printing were made in this run.

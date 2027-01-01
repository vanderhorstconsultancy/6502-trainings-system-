# Rev P engineering and sourcing verification — 1 January 2027, 23:20 SGT

## Active electrical source and manufacturing outputs

PCBKit Single Board Rev P (`pvooy7m2oxmlqdp6v`) was reopened. Current source hashes:

- PCB: `2fcd7493a73f66b056b4a8533d7c3fd1c31d3c19a64379705928dbab45b43b92`
- Schematic: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- `DESIGN.md`: `1bfa577eeb32da6e957ad6269135affd5cb851862c93f89286f925083cdaa3ce`

PCBKit native check of the active board and schematic: **0 errors / 0 warnings**; all 41 enabled DRC checks evaluated. J1 is the Same Sky PJ-202AH manufacturer footprint: plated slots 3.50 × 1.00 mm (pin 1), 3.00 × 1.00 mm (pin 2), 1.00 × 3.00 mm (pin 3); original pad centres and net map retained (VIN_RAW / GND / unused switched contact). The local VIN_RAW B.Cu dogleg clears pad 2.

The factory-made output check against `build/factory_j1_verified` returned **0 errors / 0 warnings / 0 blocks**. The generated files are held to the current board: 11 Gerber/drill layers, 112 placements and 81 BOM lines. ZIP integrity passes. The factory's own preview/quote was not run. Its assembly checks still need attention: 45 references have no factory number and R3 plus DS1–DS8 have zero catalogue stock. This is not a PCBA release.

Direct KiCad 10.0.9 CLI checks report 0 error-level DRC findings, 22 PCB library-configuration warnings, 0 unconnected pads and 0 footprint errors; schematic ERC reports 0 errors and 23 local-library warnings. The active CLI configuration does not include the project's local `parts` footprint library, so these warnings remain. PCBKit's part-aware check is the clean native result; do not describe the unfiltered KiCad CLI as warning-free.

Coverage still incomplete: the `VIN_PROTECTED` trace-width check is partial because the continuous-current bound is unspecified; 68 far-from-pin/component-card checks, 74 pinout checks and 14 supply-rating checks remain partial due to missing local part cards. Define the current limit and complete component-card coverage before electrical sign-off.

## Enclosure rebase and outputs

The separate enclosure project (`pd3g6keqbojt7i36j`) was backed up and rebased to the exact active PCB and schematic hashes above. The enclosure script was rerun against the current J1-fixed board. **All 28 geometry checks pass**: closed printable solids, recorded 256 × 256 mm bed fit, no solid overlaps, eight display sight lines, EEPROM ZIF service access, 20 MX 1U keycap envelope, J1 plug/cable approach, four M3 insert pockets and assembly sequence. Base: 245.8 × 205.8 × 14.1 mm; top: 249.4 × 209.4 × 40.0 mm. New STEP/STL/3MF/GLB outputs are in the enclosure project's `enclosure/out/` folder and are tied to the current board.

Thermal analysis was **not rerun** during this rebase. The previous still-air model remains a warning: U10 board hotspot 91.8 °C at 50 °C ambient against an 85 °C model limit; heatsink envelope 90 °C; PETG base 63 °C against a 70 °C reference. These are model estimates, not measurements. PETG/ASA documentation remains inconsistent. Do not print the full enclosure until thermal analysis is rerun, material is reconciled and physical fit/thermal testing passes.

## Purchasing refresh

- **Adapter:** AMPUL AM4262 page checked 1 January 2027: €5.86 excl. VAT, listed in stock; 8 V DC / 1 A / 8 W, centre-positive, 5.5 × 2.1 mm plug, 100–240 V AC input, 1 m cable, IP22. This supersedes the prior €5.84 workbook/addendum snapshot. The canonical workbook and procurement addendum were updated to €5.86. The listing does not provide adequate loaded regulation/ripple evidence; safety/compliance documents and Singapore landed cost remain unqualified. Continue first power-up with a current-limited 8.0 V bench supply. [AMPUL AM4262](https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm).
- **Custom keycaps:** Yuzu custom KAM is the most fully specified option for 20 × 1U legends (0–9, A–F, R, G, S, X). Public pricing is US$1.10/u below 45u: US$22 for 20, plus US$15 shipping to most destinations, indicative US$37 before any Singapore local/import charges. Yuzu documents a uniform KAM profile, standard MX cross-mount, custom legends and photo approval before dispatch. Exact checkout and proof still need review. [Custom pricing](https://yuzukeycaps.com/custom-keycaps) · [Compatibility/profile guide](https://yuzukeycaps.com/guides/keycap-profiles) · [Shipping](https://yuzukeycaps.com/guides/orders/shipping).
- **Lower-cost local lead:** Growerks Singapore advertises 2D printed custom keycaps from S$1–2 each, or S$20–40 indicative for 20. It has not published proof of 1U size, MX cross-stem compatibility, profile/material or a firm 20-piece quote. Treat it as a quote lead only, not an approved substitute. [Growerks](https://growerks.com.sg/custom-clickers-keycaps-singapore/).

No BOM quantities, component ownership, inventory quantities or order statuses changed. The adapter price-only refresh was carried into the canonical purchasing workbook and procurement addendum. No keycap option was approved for purchase.

## Repository and release boundary

The complete J1-fixed handoff ZIP was regenerated after the workbook/addendum refresh and passed its embedded SHA-256 manifest. Handoff ZIP SHA-256: `146d4e5a9738df673906be00132852feeb7b0d299ada3b439bd689391445e91a`. Bare-board Gerber ZIP SHA-256 remains `736e5847e86daae1fd33af146ae01dc74176d914f1efdfcbffc7d0061230891a`. The current package download link in `manufacturing/GERBER_DOWNLOAD.txt` is unchanged and expires 8 January 2027.

The multipart KiCad XZ source archive in `hardware/kicad/source/` is still a historical pre-J1-repair snapshot. It must not be used for fabrication; it has not been regenerated in this run. The active source and current handoff package are available in PCBKit project `pvooy7m2oxmlqdp6v`.

**Disposition: BARE-BOARD PROTOTYPE CANDIDATE ONLY — NOT PRODUCTION OR PCBA READY.** No order, payment, factory submission, print job or other external commitment was made.

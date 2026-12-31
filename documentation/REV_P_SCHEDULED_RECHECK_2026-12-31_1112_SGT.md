# Rev P scheduled verification — 31 December 2026, 11:12 SGT

## Fresh source review

Reviewed the GitHub `main` head (previous head: `449c3ddb7b4e7fb97c5fa02067901f03fa87d8ce`) and reopened the PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v` plus the separate enclosure project `pd3g6keqbojt7i36j`.

The active Single Board Rev P source hashes remain:

- `board.kicad_pcb`: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`

Fresh native command: `pcbkit check board.kicad_sch board.kicad_pcb --json --all`.

- PCB: 1 hard error, 0 warnings. The only finding is J1 `footprint_holes`.
- Schematic: 0 ERC errors and 0 warnings.
- Enabled PCB DRC coverage: 41/41.
- VIN_PROTECTED current-dependent track-width check remains partial because its design current is not declared.
- 68 PCB component-card/proximity evidence items remain unresolved; schematic evidence gaps remain as recorded in the prior audit.

J1 is at (225.0, 175.0), rotation 180°. The native checker reports the installed custom footprint has 1.60 × 1.00 mm slots for leads requiring 3.50 × 1.00 mm, 3.00 × 1.00 mm and 3.00 × 1.00 mm. It suggests `pcbkit:BarrelJack_CUI_PJ-202AH_Horizontal`, but that suggested library footprint is not in the project tree. The only local PJ-202AH footprint file found is the existing project-specific `parts.pretty/parts.pretty/BarrelJack_Pin2mm_PJ-202AH.kicad_mod`, which is the failing geometry. No footprint, board or schematic edit was made.

## New enclosure provenance correction

The earlier enclosure status said its board source differed from the active board. That statement is now stale.

The enclosure project's root `board.kicad_pcb` SHA-256 is exactly the active board hash above. Its `enclosure/enclosure.py` SHA-256 is `e295fde612b6627b3e8309fbf2b6aa7347c2129349e9b81f1a3147e807440d46`, exactly matching the saved `out_active_20261227/manifest.json` program hash. That manifest also records the same board hash and 28 passed / 0 failed checks. Thus the saved active enclosure exports are tied to the exact active PCB and enclosure program.

The manifest does not record a schematic hash, so full two-source provenance is not established. This does not negate the exact PCB/program match.

The saved geometry report records closed base and top solids, each within the stated 256 mm printer bed; a 20-key MX 1U envelope; and the connector/service-access checks. This is model geometry evidence, not physical fit qualification.

Thermal qualification remains a blocker: prior saved model result is U10 board hotspot 91.8 °C at 50 °C ambient, above the 85 °C model limit; the heatsink envelope is 90 °C and PETG base is 63 °C against a 70 °C reference. Do not print the enclosure until the regulator/heatsink/board/case thermal behaviour is measured under a representative full-display load and material suitability is resolved.

## Current public sourcing snapshot — 31 December 2026

- Same Sky PJ-202AH / DigiKey Singapore: S$1.18 ex-GST (S$1.2862 including GST) at quantity one; 33,477 listed in stock in the current search result; 17-week standard manufacturer lead time. This is a listing snapshot, not reserved stock. [DigiKey listing](https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450)
- AMPUL AM4262: supplier page confirms 8 V DC, 1 A, 8 W, centre-positive 5.5 × 2.1 mm plug and 1 m cable. Previous listing snapshot was €5.86 ex-VAT; this run did not obtain a fresh price confirmation. Singapore landed cost, loaded regulation/ripple and safety-document suitability remain unqualified. [AMPUL product page](https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm)
- Yuzu custom keycaps: current official pricing is US$1.10 per unit for sets under 45u; 20 × 1u gives US$22. Shipping page says US$15 to most destinations and Singapore is usually under a week after dispatch. Production/photo approval is up to nine working days. The exact 20-key artwork and installed clearance remain unapproved. [Custom keycap designer](https://yuzukeycaps.com/custom-keycaps) · [Shipping information](https://yuzukeycaps.com/guides/orders/shipping)

## Disposition

**ENGINEERING CANDIDATE — FABRICATION HOLD.**

No board, schematic, footprint, BOM, purchasing list, inventory quantity, workbook, enclosure geometry or manufacturing export was changed. No purchase, payment, supplier contact, factory submission or print job was made.

Next priorities:
1. Obtain or author a manufacturer-CAD-backed J1 footprint and verify pad numbering, nets, copper/mask clearances, board-edge clearance and assembly envelope before adoption.
2. Establish the continuous VIN_PROTECTED current requirement and complete track/thermal qualification.
3. Close component evidence gaps.
4. Measure the enclosure thermal behaviour and reconcile material choice.
5. Qualify the adapter and complete keycap artwork/fit approval.

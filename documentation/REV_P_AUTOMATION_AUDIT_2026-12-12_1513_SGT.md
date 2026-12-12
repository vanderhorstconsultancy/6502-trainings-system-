# Rev P automation audit — 12 December 2026, 15:13 SGT

## Source reviewed
- PCBKit project: `pvooy7m2oxmlqdp6v`, active root files `board.kicad_sch` and `board.kicad_pcb`.
- PCBKit project directory is not a Git checkout; no attempt was made to push its local working directory directly.
- Active schematic SHA-256: `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`.
- Active PCB SHA-256: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`.
- GitHub `main` was reviewed at commit `4396d5a1793f49a698a8f636e4fb947f10ade51d`; the live status and manufacturing release notes were fetched before this audit was written.

## Fresh verification
- PCBKit explicit schematic check: no syntax problems and no ERC violations.
- PCBKit explicit PCB check: no syntax problems, no DRC violations and no unconnected pads. Its schematic/PCB comparison reports only H1–H4 as extra PCB footprints, at the four intentional mounting-hole positions.
- Active-board enclosure check: **36/36 checks pass**. Board 240 × 200 × 1.6 mm; base 245.7 × 205.7 × 14.1 mm; top 250 × 210 × 40 mm; both printed parts fit the stated 256 × 256 × 256 mm envelope. Largest overlap 0.0000 mm³. Minimum roof-to-Aavid 523002B00000G heatsink gap 2.50 mm. Connector access, display sight lines, 1U keycap envelope, inserts and screws all pass CAD checks.
- This is a CAD check only. No new STEP/STL/3MF rebuild was requested or claimed in this run; physical print fit, strength and thermal performance remain unverified.
- PCBKit reports the project contains many archived board alternatives. Checks above explicitly target the active root files, not an archived revision.

## U5 DIP-24 socket sourcing clarification
- Active U5 footprint: `DIP-24_W15.24mm_Socket`; 24 plated through-hole pads, 2.54 mm pitch, 15.24 mm row spacing, 1.60 mm pad diameter and 0.80 mm drill.
- CNC Tech `245-24-1-06` is a genuine through-hole, kinked-pin DIP-24 socket. DigiKey Singapore lists 2.54 mm post pitch, 15.24 mm row spacing, 3.15 mm termination-post length, 1 A rating, active status, 806 in stock and S$1.47 each at the time indexed. DigiKey SKU shown by the Singapore page is `1175-2554-ND` (not the previously recorded `1175-1480-ND`; that older SKU should be corrected in procurement records only after a direct current supplier-page confirmation).
- The available product attributes do **not** state the post diameter. Therefore compatibility with the PCB's 0.80 mm finished drill is not fully proven. Keep this part as a candidate, not an approved purchase.
- PCBKit parts-library search again returned CONNFLY `DS1009-24AT1WX-0A2` and XFCN `IC254V-12-24-0743-P1524`, but their supplied footprints are SMD/8.89 mm row-spacing variants; do not substitute them for the 15.24 mm through-hole footprint.

## Adapter sourcing
- No verified exact adapter found. Required: regulated 8 V DC, at least 1 A, centre-positive, exact 5.5 mm OD × 2.0 mm ID barrel plug for CUI PJ-102A.
- Search results for 8 V / 1 A supplies repeatedly specify 5.5 × 2.1 mm, not 2.0 mm. These are explicitly not approved substitutes. The Singapore SoundTeoh SPS-EU8 is S$20.40 and regulated but its selectable outputs are 3/5/6/9/12/15 V, so it does not meet the 8 V target. Do not list either as a selected adapter.
- No adapter, plug conversion or power-jack change was made.

## Keycap sourcing
- Required 20 legends remain `0–9, A–F, R, G, S, X`, all 1U with MX-cross stems.
- Ktechs White on Black with Sublegends is listed at S$35, 143 keys, Cherry profile, PBT dye-sublimation, with Korean/Japanese/Arabic sublegend variants. The listing does not expose a per-key 1U inventory or prove the exact 20 keys in the required arrangement. Keep as a candidate only; exact 20-key coverage and chosen sublegend variant remain unconfirmed.
- No keycap substitution or purchase was made.

## Purchasing pack consistency audit
- Current PCB BOM: 112 references (113 CSV rows including header).
- Socket-only assembly BOM: 8 data rows including grouped references; the existing U3 28-pin ZIF is owner-supplied, and the assembler must not supply or fit IC chips. The other 14 socket positions remain in the purchase scope.
- Purchasing full BOM: 112 data rows; inventory checklist: 127 data rows; supplier order list: 54 data rows; other-suppliers list: 16 data rows.
- Workbook files exist in both `purchasing/` and `release/04_order_pack/`. These records remain the working pack; no new SKU has passed the geometry/electrical checks needed to justify changing quantities, prices or workbook contents.
- Do not treat historical indicative prices or stock snapshots as live checkout quotations. Recheck tax, shipping, stock and exact package at order time.

## Release disposition and first-article risks
**First-prototype candidate only; not production-approved and not turnkey-assembly-ready.**
- The previously recorded JLCPCB code gap remains 46/112 placements; factory placement/rotation preview is still required. Bare-board fabrication and turnkey assembly must not be conflated.
- Prior model-based thermal concern remains: U10 L7805 board temperature 93.2 °C at 50 °C still-air scenario, with 1.13 W dissipation. Measure regulator tab/heatsink and nearby PCB temperature under the actual worst-case load.
- Prior MAX7219 U6 PDN model remains a warning, not a measurement: approximately 3.2 Ω peak at 37.6 MHz versus 1.64 Ω target; measure +5 V ripple directly at U6 under full display load.
- Physical first-article checks remain CPU and ACIA clocks, UART levels, keypad, MAX7219, EEPROM CE/OE/WE timing and full-image readback, supply polarity, regulator temperature and 5 V ripple.
- No schematic, PCB geometry, BOM quantities, purchasing lists, inventory, workbook, enclosure source or manufacturing export was changed in this run. No order, payment or irreversible external action was made.

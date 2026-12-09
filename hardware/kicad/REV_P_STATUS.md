# 6502 Hex Trainer Rev P — live status (8 Dec 2026)

## Current candidate
- Single integrated two-layer through-hole PCB, 240 x 200 mm; 6502 DIP CPU, AT28C256E 28-pin ZIF socket, eight 0.56-inch MAX7219-driven displays and 4 x 5 mechanical keypad.
- CPU clock: owner's 1.000 MHz oscillator drives CPU directly. No divide-by-two stage.
- ACIA clock: independent 1.8432 MHz oscillator divided by four to 460.8 kHz for MC68B50 RxCLK/TxCLK.
- Power: regulated 8 V DC adapter preferred (9 V fallback), PTC fuse, TVS, series 1N5819 reverse-polarity protection and ST L7805ABV linear regulator. Optional protected 5 V USB-TTL input selected by JP1; never parallel the two sources. Do not use 12 V as the default.
- U10 heatsink/case model: Aavid 523002B00000G, 13.6 C/W, 25.4 x 12.7 x 29.97 mm, exposed through the ASA case roof.
- TTL UART header J3: GND, TX, RX; no VCC pin.
- EEPROM /WE is controlled by W65C22S PB7 through EEPROM_WE_N and pulled high by R11.

## Latest software verification
- Firmware build PASS; ROM image 32,768 bytes; SHA256 `7a785392f5fb45f58844a664abe6ace7c795fa02f7dd78879aaed0d1fa421026`.
- Six firmware regression suites PASS, including SRAM updater simulations; physical EEPROM timing remains unverified.
- Intel HEX checksum and byte-for-byte binary comparison PASS.
- Host serial flasher `firmware/tools/flash_eeprom.py` included in firmware package.

## Latest PCB and enclosure verification
- KiCad 10 DRC: exit 0, zero unconnected pads, zero footprint errors; 22 custom footprint-library configuration warnings only.
- KiCad 10 ERC: exit 0, zero errors; 23 local footprint-link configuration warnings only.
- Enclosure rebuilt from current board: all 36 mechanical checks PASS; two-piece ASA case fits 256 x 256 mm bed; minimum top-to-heatsink clearance 2.50 mm.
- BOM regenerated from active schematic and cross-checked against PCB: 112 fitted parts, zero missing purchase MPNs. Seven board IC/oscillator parts and the ZIF socket are marked user-owned.
- JLCPCB bare-board pre-review generated: 2-layer 240 x 200 mm board, 112 placements and 81 BOM lines. 46/112 parts lack LCSC/JLCPCB numbers, so this is a bare-board quote, not a turnkey assembly package.

## Confirmed keypad keycap legends
- User confirmed standard number/alphabet legends: 0–9, A–F, plus single-letter function legends R, G, S and X. The 4×5 order is `0 1 2 3` / `4 5 6 7` / `8 9 A B` / `C D E F` / `R G S X`. Source ordinary 1U Cherry-MX-compatible caps; no custom RESET/GO/STEP/EXAM text caps are required. This is a legend/procurement clarification only; switch matrix wiring and PCB remain unchanged.

## Independent active-file audit (8 Dec 2026, KiCad 10.0.8)
- Active PCB file: `board.kicad_pcb` (modified 8 Dec 02:11 UTC); active schematic: `board.kicad_sch` (modified 8 Dec 04:20 UTC). The active PCB is two copper layers, 240.1 x 200.1 mm by board-edge bounding box, 116 footprints, 117 nets and 2 zones.
- Fresh `kicad-cli sch erc`: exit 0, 0 errors, 23 warnings. All 23 are local `parts` footprint-library configuration/link warnings; no electrical errors.
- Fresh `kicad-cli pcb drc`: exit 0, 0 unconnected pads, 0 footprint errors, 22 warnings. All 22 are local overrides because the `parts` footprint library is not enabled in the machine's global KiCad configuration; no other DRC finding was reported.
- Fresh enclosure check against explicit active board `board.kicad_pcb`: **36/36 checks pass**. Two closed printable solids fit a 256 x 256 mm bed; 135 board solids have known heights; no overlaps; minimum roof-to-heatsink clearance 2.50 mm; M3 insert/screw and access checks pass. Actual heatsink mounting and purchased component heights still require physical confirmation.
- **Manufacturing archive is stale:** `release/01_manufacturing/board-fab.zip` timestamps 7 Dec 11:36–11:38 UTC, while the active PCB was modified 8 Dec 02:11 UTC. Do not order from this ZIP. Regenerate Gerbers, drills, BOM and CPL from the active board after the full schematic/PCB comparison and factory-rule review.
- PCBKit's automated schematic-to-PCB comparison did not complete in this run. The manual KiCad ERC/DRC results above do not establish pin-by-pin schematic/PCB equivalence.

## User decisions for first prototype (8 Dec 2026)
- User accepts the current 2.50 mm CAD clearance from the enclosure roof to the Aavid 523002B00000G heatsink for the first prototype; no further clearance redesign is requested. Verify the physical heatsink/mounting hardware before assembly.
- User accepts the modelled 5 V distribution concern for first-prototype evaluation; do not hold up the prototype solely for the 2.52 ohm / 100 MHz PDN model result. Measure 5 V ripple at U6 under full display load and record it during bring-up. This is not a production sign-off.
- User wants to proceed soon with PCB fabrication and an ASA case print. No order or paid print job has been submitted.

## First-prototype follow-up
- 5 V PDN model still flags MAX7219 U6 at 2.52 ohm / 100 MHz versus 1.64 ohm target. Measure 5 V ripple under full display load on the first board.
- Adapter SKU remains unresolved: J1 is CUI PJ-102A, requiring 5.5 mm OD / 2.0 mm ID, centre-positive. Regulated 8 V DC, 1 A is the preferred target; 9 V is fallback after headroom/thermal review. Do not assume a 5.5 x 2.1 mm plug fits.
- Confirm actual heatsink mounting kit and display heights before final case printing. Keycap legends are fixed (0–9, A–F, R/G/S/X); exact 1U MX-cross cap set/profile remains to be selected.
- Physical checks remain: CPU/ACIA clocks, UART, keypad, MAX7219, EEPROM page timing/CE/WE/OE waveforms, full-image readback, 5 V ripple and temperature.

**Disposition: first-prototype order candidate; not approved for production batch.**


## Fresh independent KiCad CLI run — 8 Dec 2026, 21:14 Singapore time
- Re-read active PCBKit root files before checks. Active PCB `board.kicad_pcb` timestamp 2026-12-08 09:17:37 UTC; schematic `board.kicad_sch` timestamp 2026-12-08 04:20:17 UTC; no design edits made in this run.
- KiCad CLI 10.0.8 PCB DRC completed with exit 0: 22 warnings, 0 unconnected pads, 0 footprint errors. All 22 are local library-configuration warnings for custom `parts` footprints not enabled in this CLI configuration; no clearance/short/outline finding was reported.
- KiCad CLI 10.0.8 schematic ERC completed with exit 0: 23 warnings, 0 errors. 22 warnings are custom `parts` footprint-library configuration warnings; one additional warning is R11's schematic footprint library identifier being blank. This is a metadata/configuration warning, not an electrical-rule error, but should be corrected in the project source and then rechecked.
- PCB source contains the R11 footprint sourcing fields (Yageo MFR-25FBF52-10K, LCSC C1519255) in its footprint metadata. This run did not change the schematic/PCB or establish complete pin-by-pin equivalence.
- PCBKit's higher-level check endpoint was unavailable during this run. Schematic-to-PCB pin/net comparison therefore remains open. Do not claim the current active files are fully released based solely on CLI DRC/ERC.
- No Gerber, drill, BOM, placement, enclosure or purchasing output was regenerated in this run. Existing manufacturing export is still the previously recorded 8 Dec export and must be regenerated after the comparison and project-library warning cleanup.
- Adapter remains unapproved: 8 V regulated, 1 A minimum, centre-positive, exact 5.5 x 2.0 mm plug required. The Singapore RS catalogue checked today primarily returned 2.1 mm plugs; no compliant SKU identified. Keycap option: Ktechs Keyreative blank Cherry profile ABS, 1.25 mm, listing shows base+add-on kit at SGD 40 and add-on-only from SGD 9; exact quantity/20-key coverage is not specified, so it remains provisional.

## Fresh active-board verification and fabrication export — 8 Dec 2026, 22:20 Singapore time
- Re-read the live PCBKit project before changes. Active project: `pvooy7m2oxmlqdp6v`; explicitly selected root `board.kicad_pcb` (the project contains many archived/trial boards). No schematic, PCB or enclosure design edits were made in this run.
- PCBKit `check` on `board.kicad_pcb`: no syntax problems, no DRC violations, nothing unconnected. Its schematic-to-PCB comparison reports only four extra PCB footprints: H1–H4, the four intentional M3 mounting holes. No other extra/missing footprint or pad-net mismatch was reported.
- PCBKit `check` on `board.kicad_sch`: no syntax problems and no ERC violations. The separate raw CLI run can still show 22/23 local custom-library configuration warnings because the machine's global KiCad library table does not enable the project's local `parts` library; these warnings are not electrical or copper-rule violations. R11's schematic footprint library identifier remains a metadata warning to tidy, not an electrical error.
- Rebuilt verification of enclosure against explicit active `board.kicad_pcb`: **36/36 checks pass**. Base 245.8 × 205.8 × 14.1 mm; top 249.4 × 209.4 × 40.0 mm; both fit 256 × 256 mm bed, closed printable solids. 135 board solids have known heights; no overlaps; all display/keypad/ZIF/UART/power access, M3 inserts and screws pass. Minimum top-to-Aavid heatsink gap remains 2.50 mm.
- Generated a new PCBKit KiCad fabrication export from the active board: [board-fab.zip](https://pcbkit.io/api/downloads/a6810d06-389e-4e93-bdb3-bc7aeb49d877/board-fab.zip) (temporary link, one week from 8 Dec). Export reports 2 copper layers, 240.0 × 200.0 mm, closed outline, 10 Gerbers; plated drill 1,012 holes (3 slots), NPTH 64; 112 placements (109 top, 3 bottom); 81 BOM lines / 112 parts. Factory placement preview still needs human inspection. 46/112 components lack JLCPCB/LCSC part numbers: bare-board fabrication only, not turnkey assembly.
- Fresh PCBKit thermal analysis (50 °C still-air, enclosure model): board under U10 L7805ABV reaches 93.2 °C (model limit 85 °C); regulator is modelled shedding 1.13 W. This is a significant modelled thermal concern and needs real first-board temperature measurement; the model does not provide regulator junction temperature. Do not call this thermally cleared.
- Fresh +5 V PDN analysis: 3.2 Ω peak at 37.6 MHz at U6 versus 1.64 Ω target (1.9×); modelled 152 mA step gives 487 mV. U1/U8/U9/U7/U13/U3/U5 decoupling distance warnings also remain. This is a model, not a measured ripple result. User previously accepted evaluating the current power distribution on the first prototype; retain mandatory ripple measurement at U6 under full display load.
- Purchasing remains open: no exact regulated 8 V, ≥1 A, centre-positive 5.5 × 2.0 mm adapter SKU approved. Ktechs Keyreative blank Cherry-profile caps remain provisional because exact included quantity/20-key coverage is not stated. Confirm switch/keycap fit and exact cap count before purchase.
- No PCB, component or case order was submitted; no paid or irreversible action was taken. This export is a fresh fabrication candidate, not production approval. Before submitting: inspect factory Gerber/placement preview; decide whether to accept the modelled U10 temperature risk for a monitored prototype or request a thermal mitigation; confirm adapter and keycap kit.


## Scheduled active-file verification and fresh fabrication export — 9 Dec 2026, 18:15 SGT
- Re-read the active PCBKit project `pvooy7m2oxmlqdp6v` before checking. Active root files are `board.kicad_pcb` and `board.kicad_sch`; no design-file edits were made. SHA-256: PCB `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`; schematic `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`.
- Fresh PCBKit schematic check: syntax clean; ERC zero violations. Fresh PCB check: syntax clean; DRC zero violations and nothing unconnected. Schematic/PCB comparison reports four extra PCB footprints H1–H4 at the four corners; these are the intentional M3 mounting holes. The comparison therefore is not a literal zero-difference result, but no electrical pad/net discrepancy was reported.
- Fresh explicit enclosure check against `board.kicad_pcb`: **36/36 checks pass**. Base 245.7 × 205.7 × 14.1 mm; top 250.0 × 210.0 × 40.0 mm; both closed printable solids fit the 256 × 256 mm bed. No overlaps; 2.50 mm top-to-Aavid 523002B00000G clearance; M3 inserts/screws, ZIF, display, keypad and connector access checks pass. This is CAD fit evidence, not strength/drop testing.
- Regenerated fabrication package from the active PCB: [board-fab.zip](https://pcbkit.io/api/downloads/e372f5ad-e946-42e8-8777-9e06e210ff3b/board-fab.zip) (temporary PCBKit link, approximately one week). Export: two copper layers, 240 × 200 mm, closed outline, 10 Gerbers; 1,012 plated holes (3 slots), 64 NPTH; 112 placements (109 top, 3 bottom); 81 BOM lines / 112 parts. 46/112 parts lack JLCPCB/LCSC part numbers; this is bare-board fabrication plus manual sourcing, not turnkey assembly. Factory placement/rotation preview still requires human inspection.
- Fresh PCBKit heat analysis (50 °C still-air case scenario): board under U10 is 93.2 °C (model limit 85 °C), with U10 modelled at 1.13 W. This supersedes the older 111 °C figure for this particular current analysis configuration; do not treat either simulation as a physical measurement or thermal clearance. Measure regulator/heatsink temperature on the first board.
- Fresh +5 V PDN analysis: peak 3.2 Ω at 37.6 MHz at U6 versus 1.64 Ω target; modelled 152 mA step corresponds to 487 mV. The solver also reports distant local bypass capacitors. User previously accepted evaluating this concern on the first prototype; measure ripple directly at U6 under full display load.
- Procurement unchanged: exact regulated 8 V, ≥1 A, centre-positive adapter with 5.5 × 2.0 mm plug remains unverified; common Singapore listings found in this search use 2.1 mm plugs and are not approved substitutes. The 143-key Ktechs PBT set remains a SGD 35 candidate, but individual 1U coverage of all 20 legends (0–9, A–F, R, G, S, X) is not proven. Do not mark it approved.
- No schematic, PCB, BOM, workbook or order-list changes were made. No purchases, paid services or external orders were submitted. Disposition remains **first-prototype candidate only**, with factory preview, adapter, keycap coverage and physical thermal/electrical bring-up outstanding.


## Scheduled active-file audit and regenerated fabrication export — 9 Dec 2026, 20:18 SGT
- Re-read GitHub `main` status/purchasing notes and PCBKit project list before checks. Active PCBKit project remains `pvooy7m2oxmlqdp6v`; explicitly selected root files `board.kicad_pcb` and `board.kicad_sch`. No design source edits made.
- Active file SHA-256 at audit: PCB `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`; schematic `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`.
- Fresh PCBKit schematic check: syntax clean, ERC zero violations. Fresh PCB check: syntax clean, DRC zero violations, nothing unconnected. PCBKit schematic/PCB parity reports four extra PCB footprints H1–H4 at (6,194), (229,6), (6,6), (229,194) mm; these are the four intended mechanical M3 mounting holes. No electrical pad/net mismatch reported. This is not a literal zero-difference comparison.
- Fresh enclosure check against explicit active PCB: **36/36 checks pass**. Base is one closed solid 245.7 × 205.7 × 14.1 mm; top is one closed solid 250.0 × 210.0 × 40.0 mm; both fit the 256 × 256 × 256 mm printer envelope. All 135 board solids have known heights; zero overlap; minimum top-to-Aavid 523002B00000G clearance 2.50 mm; display/keypad/ZIF/connector access, 1U keycap clearance, barrel plug body/cable clearance, four M3 heat-set inserts and M3 × 8 screws pass. CAD fit is not a strength or impact test.
- Regenerated KiCad fabrication export from the active root PCB: [board-fab.zip](https://pcbkit.io/api/downloads/8d535f34-b809-4bcd-a3f6-1863f1dc7183/board-fab.zip) (temporary PCBKit download, one week). Export reports 2 copper layers, 240.0 × 200.0 mm, closed outline, 10 Gerbers; plated 1,012 holes including 3 slots; NPTH 64; 112 placements (109 top, 3 bottom); 81 BOM lines / 112 parts. 46/112 parts have no JLCPCB/LCSC assembly code, so the export is bare-board plus manual component sourcing, not turnkey assembly. Placement rotations still require factory preview inspection.
- Sourcing remains unresolved: no exact regulated 8 V, ≥1 A, centre-positive 5.5 × 2.0 mm adapter SKU is verified. Current Singapore catalogue checks surfaced 5.5 × 2.1 mm and 5.5 × 2.5 mm products, which are not accepted substitutes. The 143-key SGD 35 Ktechs PBT set remains only a candidate until seller confirms the exact 20 1U legends and quantities.
- Existing workbook, BOM, inventory and supplier lists were not overwritten: the fresh export's grouped BOM/placement output has not been fully reconciled to the per-reference purchasing workbook. Existing order-pack ZIP and enclosure binaries remain as previously recorded; this export link is a new temporary file, not yet added to the repository archive.
- No PCB/schematic design changes, orders, paid services or irreversible actions. First-prototype candidate only. Before fabrication submission, inspect the factory Gerber/placement preview. During first-article bring-up measure U10 regulator/heatsink temperature and +5 V ripple at U6 under full display load; current model warnings remain (U10 board temperature 93.2 °C at 50 °C ambient model condition; U6 PDN peak 3.2 Ω vs 1.64 Ω target). Physical EEPROM timing, clock, UART and keypad tests also remain.

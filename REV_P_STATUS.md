# 6502 Hex Trainer Rev P — live status (7 Dec 2026)

## Current candidate
- Single integrated two-layer through-hole PCB, 240 x 200 mm; 6502 DIP CPU, AT28C256E 28-pin ZIF socket, eight 0.56-inch MAX7219-driven displays and 4 x 5 mechanical keypad.
- CPU clock: owner's 1.000 MHz oscillator drives the CPU directly. No divide-by-two stage in the CPU clock path.
- ACIA clock: independent 1.8432 MHz oscillator divided by four to 460.8 kHz for MC68B50 RxCLK/TxCLK.
- Power: 9 V DC barrel input, PTC fuse, TVS, series 1N5819 reverse-polarity protection and ST L7805ABV linear regulator. Optional protected 5 V USB-TTL input selected by JP1; never parallel the two sources.
- U10 heatsink/case model: Aavid 523002B00000G, 13.6 C/W, 25.4 x 12.7 x 29.97 mm, exposed through the roof. Case changed to ASA.
- TTL UART header J3: GND, TX, RX; no VCC pin.
- EEPROM /WE is controlled by W65C22S PB7 through EEPROM_WE_N and pulled high by R11.

## Latest software verification
- Firmware build PASS; ROM image 32,768 bytes; SHA256 `7a785392f5fb45f58844a664abe6ace7c795fa02f7dd78879aaed0d1fa421026`.
- Six firmware tests PASS, including the end-to-end SRAM updater: 512 CRC-checked pages, 32,750 writable EEPROM bytes read back, PB7 write protection restored, reset completed.
- Intel HEX checksum and byte-for-byte binary comparison PASS.
- Host serial flasher `firmware/tools/flash_eeprom.py` included in the firmware package.

## Latest PCB and enclosure verification
- KiCad 10 DRC: 0 unconnected pads; 21 project-local footprint-library configuration warnings remain. No copper/clearance/track violations reported.
- Schematic/PCB pad-net comparison previously passed with zero mismatches; rerun ERC after release sync.
- Enclosure rebuilt from the current board: all 36 mechanical checks PASS; two-piece ASA case fits 256 x 256 mm bed; minimum top-to-heatsink clearance 2.50 mm; displays, keypad, ZIF lever, connectors and barrel plug access clear.
- Current enclosure exports are in `enclosure/out/`; the previous release STL/STEP files must be replaced from this build before fabrication.

## Open before manufacturing release
- +5 V PDN remains above target at the MAX7219: 2.52 ohm at 100 MHz vs 1.64 ohm target; C29 effective resonance is 45.6 MHz. Do not mark PDN closed.
- Thermal analysis still flags the board under U10 at 111 C at 50 C still-air assumptions. The heatsink model and ASA case improve the mechanical/thermal arrangement, but do not substitute for a measured thermal result. Consider a buck preregulator or a lower-voltage input if measurements confirm excess dissipation.
- Verify actual Aavid heatsink mounting hardware, clearance and datasheet dimensions before ordering/printing.
- Physical first-article checks remain: CPU/ACIA clocks, UART levels, keypad, MAX7219, EEPROM page timing/CE/WE/OE waveforms, full-image readback, 5 V ripple, regulator/heatsink and case temperatures.
- KiCad local footprint-library configuration warnings must be resolved or documented on the user's target installation.

**Disposition: engineering candidate only — not approved for manufacture or ordering.**

## Automated engineering run — 13 Dec 2026, 20:20 SGT
- Reopened PCBKit project `pvooy7m2oxmlqdp6v`; active root schematic/PCB hashes remain `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427` and `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`. No electrical design edits.
- Fresh explicit schematic check: no syntax problems, zero ERC violations. Fresh explicit PCB check: no syntax problems, zero DRC violations and nothing unconnected. Its wrapper returns INVALID_ARGUMENT only because comparator sees the four intentional PCB-only mounting-hole footprints H1–H4; the DRC output itself is clean.
- Fresh active-board enclosure check: **36/36 pass**. Base 245.7 × 205.7 × 14.1 mm; top 250 × 210 × 40 mm; both fit 256 mm printer envelope; zero overlaps; minimum roof-to-Aavid 523002B00000G clearance 2.50 mm. CAD-only; physical fit and strength remain untested.
- Fresh KiCad fabrication export: https://pcbkit.io/api/downloads/e31ac43e-66c2-4c64-84f1-3bc35308be7f/board-fab.zip (temporary one-week link). 2 copper layers, 240 × 200 mm, closed outline, 10 Gerbers, 1,012 plated holes (3 slots), 64 NPTH, 112 placements (109 top/3 bottom), 81 BOM lines. 46/112 placements lack JLCPCB/LCSC part codes; factory placement/rotation preview remains required. Bare-board package only.
- Fresh heat analysis (50 °C still-air scenario): U10/L7805 board-under-part 93.2 °C at 1.13 W, above the model's 85 °C limit; heatsink outer surface modelled at about 93 °C. Fresh PDN: +5V at U6 peaks at 3.2 Ω at 37.6 MHz against 1.64 Ω target; modelled 152 mA step gives 487 mV. Several logic IC decouplers are 8.39–28.4 mm away. These are models, not measurements; owner previously accepted first-prototype evaluation. Measure U10/heatsink/nearby PCB temperatures and U6 5 V ripple under full display load before extended use.
- Repaired stale current order-pack workbook: copied the verified authoritative six-sheet purchasing workbook into `release/04_order_pack/6502_RevP_Order_and_Inventory.xlsx`. Reopened and verified four current workbook copies (`purchasing/`, `release/01_manufacturing/`, `release/04_order_pack/`, `release/05_purchasing/`) are byte-identical SHA-256 `e7a4d1005b9dc0f9d07d646c119feef69dcdc07af9b25a6a0f708ee1792599b3`, with six sheets including `Assembly Socket BOM` and 128 Inventory Check rows. The dated 7 Dec archive and 9 Dec order-pack snapshots remain historical; do not use them as current purchasing authority. GitHub binary workbook sync remains outstanding.
- Cross-checked U5 CSVs: assembly BOM, inventory checklist and other-suppliers order list consistently reject CNC Tech 245-24-1-06 / DigiKey 1175-2554-ND; do not buy or enlarge the 0.80 mm PCB drill. Replacement socket remains unresolved.
- Current Ktechs keycap listings show S$35, 143-key, Cherry-profile PBT dye-sub sets, but seller pages do not publish a key-by-key map confirming the 20 exact 1U legends. Candidate only. Adapter still lacks a verified regulated 8 V DC, ≥1 A, centre-positive supply with exact 5.5 × 2.0 mm plug for CUI PJ-102A; no 2.1 mm substitute approved.
- No orders/payments. Disposition remains first-prototype candidate, not production-approved or turnkey-assembly-ready. Physical thermal, U6 ripple, EEPROM timing and case fit/strength tests remain open.

## Automated engineering run — 13 Dec 2026, 21:10 SGT
- Reopened PCBKit project pvooy7m2oxmlqdp6v and explicitly selected active root files board.kicad_sch / board.kicad_pcb (not any of the 147 archived/alternate PCB files). SHA-256 unchanged: schematic e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427; PCB dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f.
- Fresh KiCad checks: schematic syntax clean, ERC zero violations. PCB syntax clean, DRC zero violations and nothing unconnected. Cross-file comparator reports only H1–H4 as PCB-only footprints at (6,194), (229,6), (6,6), (229,194) mm; these are the four intended mounting holes. Tool wrapper exits INVALID_ARGUMENT for these four expected mechanical footprints; the underlying DRC result is clean.
- Fresh enclosure check against board.kicad_pcb: ALL 36 CHECKS PASS. Board 240 x 200 mm; ASA base 245.7 x 205.7 x 14.1 mm and top 250 x 210 x 40 mm, both fit 256 mm bed; 135 board solids, 10 placed parts; zero overlaps; minimum top-to-Aavid 523002B00000G clearance 2.50 mm; keypad, displays, ZIF lever, connectors, barrel plug, reset switch and M3 hardware checks pass. CAD only; printed fit/strength remain untested.
- Fresh heat model (50 C still air, current enclosure model): U10 board-under-part 93.2 C at 1.13 W, above 85 C model limit; heatsink warmest surface about 93 C. Fresh PDN: +5V at U6 peaks 3.2 ohm at 37.6 MHz vs 1.64 ohm target (1.9x); 152 mA modelled step gives 487 mV. Nearest decouplers are 8.39–28.4 mm from several logic ICs; C29 loop 4.6 nH and resonates near 50 MHz. These are model results, not measurements. Keep PDN open; measure U10/heatsink/PCB temperatures and U6 rail ripple under full eight-display load on first article.
- Fresh KiCad fabrication export: https://pcbkit.io/api/downloads/cafa7436-0e12-49e4-8521-82a663b4c0c3/board-fab.zip (temporary one-week link). 2 copper layers, 240 x 200 mm, closed outline, 10 Gerbers; 1,012 plated holes (3 slots), 64 NPTH; 112 placements (109 top/3 bottom), 81 BOM lines. 46/112 placements have no JLCPCB/LCSC part number. Factory placement/rotation preview still required. Bare-board fabrication export only; not a turnkey assembly pack.
- Important adapter-spec correction from the active scripts/design.py and schematic design note: J1 is CUI PJ-102A (5.5 mm OD / 2.0 mm ID), and the active design explicitly says “Prefer a regulated 9V barrel adapter; 12V operation requires thermal verification.” The recurring 8V wording in earlier progress notes is not supported by the current design source. Purchasing requirement should therefore be treated as regulated 9V DC, centre-positive, exact 5.5 x 2.0 mm plug; confirm polarity/current against the actual adapter label and design before purchase. Do not use 12V until thermal verification. No adapter has been qualified or purchased in this run.
- GitHub U5 assembly BOM and inventory CSV still consistently mark CNC Tech 245-24-1-06 / DigiKey 1175-2554-ND REJECTED — DO NOT BUY because its drawing calls for a 1.00 mm hole versus the active 0.80 mm drill. No replacement qualified. Workbook remote binary sync remains outstanding; no binary workbook changes made.
- Keycap selection remains open: Ktechs 143-key sets are candidates only; seller listing does not prove all 20 required 1U legends/positions. No BOM status promoted. No orders, payments, or electrical design edits. Disposition: engineering candidate only, not approved for manufacture or ordering.

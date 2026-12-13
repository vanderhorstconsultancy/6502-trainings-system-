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


## Fresh follow-up — 8 Dec 2026, 17:12 Singapore time
- Explicit PCBKit check on active `board.kicad_pcb`: no syntax problems, no DRC violations, nothing unconnected. Explicit check on `board.kicad_sch`: no syntax problems, no ERC violations. KiCad CLI 10.0.8 reports only 22 DRC / 23 ERC custom `parts` library configuration warnings; zero unconnected pads and zero footprint errors.
- Fixed a real metadata-only schematic/PCB discrepancy: R11 footprint now carries hidden MPN `MFR-25FBF52-10K`, Manufacturer `YAGEO`, LCSC `C1519255`, Supplier `LCSC / JLCPCB` and Supplier Part Number `C1519255`. Follow-up comparison leaves only H1–H4 as intentional PCB-only mounting holes. No electrical geometry or nets changed.
- Re-exported current board: https://pcbkit.io/api/downloads/91076422-48f2-4d9a-a653-c4004a3812a2/board-fab.zip (one-week link). 10 Gerbers, closed outline, 1,012 plated holes including three slots, 64 NPTH, 112 placements, 81 BOM lines; 46 parts still lack LCSC codes, so bare-board only.
- Active-board enclosure check: 36/36 pass, min heatsink roof gap 2.50 mm. No enclosure rebuild was required because only hidden PCB metadata changed.
- BOM exception: Y2 has no MPN recorded but is marked user-owned; not a purchase gap.
- Adapter and exact 20-key legend-cap kit remain unresolved. Ktechs Keyreative blank Cherry-profile caps are a candidate only; exact coverage and price need confirmation.

## Fresh automation follow-up — 12 Dec 2026, 05:32 SGT

- Re-opened the active PCBKit project `pvooy7m2oxmlqdp6v` and confirmed the root design identity remains unchanged: `board.kicad_sch` SHA-256 `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`; `board.kicad_pcb` SHA-256 `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`.
- Explicitly targeted `board.kicad_pcb` for the enclosure check because the PCBKit project contains 148 PCB files. Fresh enclosure check: **36/36 passed, 0 failed**. Base 245.7 × 205.7 × 14.1 mm; top 250 × 210 × 40 mm; 256 mm printer envelope; zero detected overlaps; minimum top-to-Aavid 523002B00000G heatsink gap 2.50 mm. STL, STEP and 3MF outputs remain present. This is CAD verification only, not printed-fit or strength validation.
- Fresh KiCad ERC/DRC calls were attempted separately against root `board.kicad_sch` and `board.kicad_pcb`, but PCBKit returned “Your computer went away” for both. Therefore no new ERC/DRC result is claimed in this follow-up; the previous zero-violation checks remain historical evidence only.
- Purchasing files were inspected. The 7 Dec special-parts price snapshot is historical and explicitly not a live quotation. The 9 Dec purchasing README correctly retains the confirmed 20 legends `0–9, A–F, R, G, S, X`, but exact 1U MX-cross coverage/profile is still unconfirmed. Adapter remains unselected: regulated 8 V DC, ≥1 A, centre-positive, exact 5.5 × 2.0 mm plug for CUI PJ-102A. No BOM, order list, inventory or workbook edits were justified without a verified SKU/price.
- The active PCB and schematic were not modified. The PCBKit project directory is not itself a Git checkout; this status update is committed to the GitHub backup only.
- Disposition remains **first-prototype candidate, not production-approved and not turnkey-assembly-ready**. The 46/112 JLCPCB/LCSC code gap, placement/rotation preview, adapter/keycap confirmation, regulator thermal model (93.2 °C at 50 °C ambient) and MAX7219 U6 PDN peak (3.2 Ω at 37.6 MHz) remain open. Measure actual regulator/heatsink temperature and 5 V ripple on the first article.


## Assembly scope clarification — 12 Dec 2026
- User instruction: **do not include or fit IC chips in the assembly kit; include the corresponding sockets, including the U3 28-pin ZIF socket.**
- Active PCB footprint inspection confirms 15 socket footprints: U1,U2,U3,U4,U5,U6,U7,U8,U9,U11,U13,U14,U15,U16 and Y2. U3 ZIF is already user-owned; include it as customer-supplied. Source the other 14 sockets.
- The assembler leaves all IC chips out; the owner inserts them after power/polarity/clock checks. Y2's owner-owned 1.000 MHz oscillator is also left out; install a DIP-14 socket at Y2. U10 is the non-socketed TO-220 regulator and remains in the normal component assembly scope.
- Socket-only BOM: `manufacturing/ASSEMBLY_SOCKET_BOM.csv`; detailed scope: `documentation/ASSEMBLY_SCOPE_2026-12-12.md`; workbook tab: `Assembly Socket BOM`.
- Indicative exact-quantity price snapshot for 14 purchased sockets: S$11.16 before GST/shipping; verify live stock, checkout prices and U5 socket pin geometry before ordering.
- This clarifies assembly scope only. Active schematic and PCB are unchanged. No order/payment was made.


## Fresh sourcing audit — 12 Dec 2026, 11:14 SGT
- Inspected the active root PCB's U5 footprint directly with KiCad's `pcbnew`: `DIP-24_W15.24mm_Socket`, 24 plated through-hole pads, 2.54 mm pitch, 15.24 mm row spacing, 1.6 mm pad diameter and 0.8 mm drill.
- Rechecked the existing BOM candidate CNC Tech `245-24-1-06` / DigiKey `1175-1480-ND`. DigiKey's Singapore listing describes 24 positions, 15.24 mm row spacing, 2.54 mm post pitch, through-hole kinked pins, active status, 806 listed in stock and S$1.47 each. This corrects the earlier broad statement that no viable through-hole U5 candidate had been found: a geometrically matching THT candidate is already in the BOM. However, the accessible product attributes do not state the termination post diameter, so compatibility with the PCB's 0.8 mm drill is not fully proven. The BOM now records this precise remaining check rather than implying the part is a wrong SMD footprint.
- Rejected the PCBKit catalogue alternatives CONNFLY `DS1009-24AT1WX-0A2` and XFCN `IC254V-12-24-0743-P1524` despite their advertised 15.24 mm row spacing: their library footprints are SMD, 8.89 mm row spacing, and must not be substituted on this through-hole 15.24 mm PCB footprint.
- Fresh KiCad CLI verification was attempted again, but the PCBKit execution host returned “Your computer went away”; no fresh ERC/DRC pass is claimed. A fresh enclosure check was also started and remained in progress at the end of this run; the prior 12 Dec 05:32 result remains the latest completed 36/36 CAD check.
- No electrical design, BOM quantities, prices, adapter selection, keycap selection, workbook, or manufacturing outputs were altered. Only the U5 sourcing note in the socket BOM was clarified. No orders or payments were made.


## Fresh verification and electrical-model audit — 12 Dec 2026, 12:14 SGT
- Re-opened the active PCBKit project `pvooy7m2oxmlqdp6v`; the active root design remains `board.kicad_sch` and `board.kicad_pcb`. The project folder is not a Git checkout, so the GitHub backup was reviewed independently before any repository edit.
- Explicit PCBKit schematic check: no syntax problems and no ERC violations. Explicit PCB check: no syntax problems, no DRC violations and nothing unconnected. The schematic/PCB comparison reports only four PCB-only footprints H1–H4, the intentional mounting holes; no connected-pad mismatch was reported.
- Independent KiCad CLI 10 report: 0 ERC errors (23 warnings, all footprint-link/custom `parts` library configuration warnings); DRC reports 0 unconnected pads and 0 footprint errors, with 22 warnings all due to the custom `parts` library not being enabled in the headless configuration. PCBKit's explicit checks are clean; do not mistake the local library-configuration warnings for physical DRC faults.
- Fresh active-board enclosure check: **36/36 checks pass**. Current base 245.7 × 205.7 × 14.1 mm and top 250.0 × 210.0 × 40.0 mm, both fit a 256 mm printer envelope. No detected part overlaps; minimum top-to-Aavid heatsink clearance 2.50 mm. This is CAD clearance only, not printed fit, material strength or thermal validation.
- Fresh PCB physical analyses (normal detail, 12 Dec): DC model at 305 mA on +5 V reports only 6.29 mV copper drop to JP1.1; the copper-drop result is not the principal risk. Thermal model at 50 °C still air predicts U10 L7805 board temperature 93.2 °C with 1.13 W dissipation, above the model's 85 °C board threshold. Treat as a significant first-article thermal risk; measure regulator tab/heatsink and nearby PCB temperature under worst-case load. The model assumes the stated 8.88 V protected input and 311 mA input scenario; real adapter voltage/current and enclosure airflow will change the result.
- Fresh PDN model flags +5 V at MAX7219 U6: 3.2 Ω peak at 37.6 MHz against 1.64 Ω target (1.9×); the model estimates a 152 mA step could move the rail by 487 mV. Several logic IC decouplers are 8–28 mm away; C29 is 4.38 mm from U6 but resonates around 50 MHz. This is a model-based warning, not a measured ripple result. Measure +5 V directly at U6 under full display load on the first article; do not claim power integrity is signed off.
- Fresh supplier-page review: Ktechs lists the existing White-on-Black with Sublegends candidate as an in-stock 143-key Cherry-profile PBT dye-sublimated set at S$35. It is a plausible standard 1U source for the requested legends, but the exact 20 key positions/variant still need confirmation before checkout. Adapter remains on HOLD: no exact regulated 8 V, ≥1 A, centre-positive 5.5 × 2.0 mm SKU was verified. Found 7.5 V and 9 V catalogue families with 5.5 × 2.1 mm plugs, but those are not approved substitutes for the PJ-102A 2.0 mm jack.
- No electrical or mechanical design files, BOM quantities, prices, purchasing lists, inventory checklist or workbook were changed. No orders, payments or external irreversible actions were made. Disposition remains first-prototype candidate only; thermal, U6 PDN, adapter, keycap coverage and physical first-article tests remain open.


## Fresh scheduled engineering run — 12 Dec 2026, 17:16 SGT

- Reopened PCBKit project `pvooy7m2oxmlqdp6v` (Single Board Rev P) and confirmed active root design hashes are unchanged: schematic SHA-256 `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`; PCB SHA-256 `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`. The PCBKit project directory is not a Git checkout; GitHub `main` was reviewed before updating this status record.
- Fresh explicit PCBKit schematic check: no syntax problems and no ERC violations. Fresh explicit PCB check: no syntax problems, no DRC violations and no unconnected pads. Schematic/PCB comparator reports only H1–H4 as intentional PCB-only mounting-hole footprints. The connector reports a non-zero tool result because those four intentional mechanical holes differ from schematic footprints; the actual DRC result is clean.
- Fresh enclosure check against the explicit active root board: **36/36 checks pass, zero failed**. Board 240.0 × 200.0 × 1.6 mm; base 245.7 × 205.7 × 14.1 mm; top 250.0 × 210.0 × 40.0 mm; both printed parts fit 256 mm envelope. Largest overlap 0.0000 mm3. Minimum top-to-Aavid 523002B00000G heatsink gap 2.50 mm. ZIF, displays, connectors, 1U keycap clearance, barrel plug access, M3 inserts and M3 × 8 screws pass CAD checks. This does not prove printed fit, strength or thermal performance.
- Fresh physical models: U10 L7805 board-under-part temperature **93.2 °C** at 50 °C still-air scenario with 1.13 W dissipation (85 °C model threshold); the Aavid heatsink outer surface model also reaches about 93 °C. +5V at MAX7219 U6 has a **3.2 Ω peak at 37.6 MHz** against 1.64 Ω target; modelled 152 mA step corresponds to 487 mV. Remote +5 V decouplers remain 8.39–28.4 mm from several logic ICs. These are model outputs, not measured failure or ripple. User's prior instruction to evaluate PDN on first article remains in force; record actual U6 rail ripple and regulator/heatsink/nearby PCB temperatures during bring-up.
- Regenerated factory fabrication export from the active board after the clean checks: [Gerber and drill ZIP](https://pcbkit.io/api/downloads/fb543466-b7a7-496e-8f11-f8841fb6256c/board-fab.zip), valid for approximately one week from this run. Export reports 2 copper layers, 240.0 × 200.0 mm, closed outline, 10 Gerbers, 1,012 plated holes (including 3 slots), 64 non-plated holes, 112 placements (109 top, 3 bottom), and 81 BOM lines. **46/112 parts still have no JLCPCB part number**. Factory placement/rotation preview remains mandatory; this package is not a turnkey assembly release.
- Export findings do not justify changing design files or procurement records. The U5 CNC Tech 245-24-1-06 remains a through-hole geometry candidate (2.54 mm pitch, 15.24 mm row spacing), but the accessible supplier attributes do not state post diameter for the PCB's 0.80 mm drill. The current DigiKey SKU discrepancy (1175-2554-ND versus older 1175-1480-ND) remains a BOM correction hold pending exact dimensional confirmation.
- Ktechs White on Black with Sublegends remains listed at S$35, 143-key Cherry-profile PBT dye-sub set, but no key-by-key contents diagram confirms the exact 20 required 1U legends/positions. Adapter remains unresolved: no verified regulated 8 V DC, >=1 A, centre-positive supply with exact 5.5 × 2.0 mm plug for CUI PJ-102A. Do not accept 5.5 × 2.1 mm or 5.5 × 2.5 mm substitutes without explicit confirmation.
- No schematic, PCB, enclosure source, BOM, order lists, inventory checklist or workbook was modified. No orders, payments or irreversible external changes were made. Existing 46/112 assembly-code gap and physical first-article tests remain open.

**Disposition: first-prototype candidate only; not production-approved and not turnkey-assembly-ready.**


## Scheduled engineering verification — 12 Dec 2026, 20:16 SGT

- Reopened PCBKit active project `pvooy7m2oxmlqdp6v` and explicitly checked root `board.kicad_sch` and `board.kicad_pcb`. Schematic ERC: no violations. PCB DRC: no violations and nothing unconnected. Schematic/PCB comparison reports only H1–H4 as intentional PCB-only mounting-hole footprints.
- Active-board enclosure check: **36/36 passed**. Board 240.0 × 200.0 × 1.6 mm; base 245.7 × 205.7 × 14.1 mm; top 250.0 × 210.0 × 40.0 mm; both fit the 256 mm printer envelope. No detected overlaps; minimum roof-to-Aavid 523002B00000G gap 2.50 mm. CAD-only; printed fit/strength remain untested.
- Fresh KiCad-derived fabrication export: [board-fab.zip](https://pcbkit.io/api/downloads/fbac6bd0-189f-4904-8596-0594f6ee9c24/board-fab.zip), generated 12 Dec 2026. Two copper layers, 240 × 200 mm, closed outline, 10 Gerbers, 1,012 plated holes (3 slots), 64 NPTH, 112 placements (109 top/3 bottom), 81 grouped BOM lines. 46/112 parts lack JLCPCB/LCSC codes; bare-board fabrication only. Factory placement/rotation preview remains to inspect.
- Fresh model: U10/L7805 board temperature 93.2 °C in 50 °C still air, dissipating 1.13 W; warning threshold 85 °C. MAX7219 U6 +5 V PDN peak 3.2 Ω at 37.6 MHz vs 1.64 Ω target; estimated 152 mA step produces 487 mV. These are model outputs, not measurements. User's accepted first-prototype evaluation decision is retained; measure regulator/heatsink temperature and +5 V ripple at U6 under full display load before extended operation.
- Voltage-drop model at the configured 9 V input scenario: +5V_REG drop to JP1 is 6.29 mV at 305 mA; do not infer 8 V adapter thermal performance from the 9 V scenario. Re-run thermal/headroom evaluation for the selected supply before prolonged use.
- Purchasing workbook audit found the root workbook had stale U5 distributor SKU `1175-1480-ND` despite the corrected CSV. The U5 row was corrected to DigiKey `1175-2554-ND`, unit snapshot S$1.47, 806 listed stock, 20-week manufacturer lead time. DigiKey confirms THT kinked pins, 24 positions, 2.54 mm pitch, 15.24 mm row spacing and 3.15 mm post length, but does **not** publish post diameter. U5 remains unapproved until post diameter is confirmed against the 0.80 mm PCB drill.
- Synchronized workbook tabs `Other Suppliers`, `Inventory Check`, and `Assembly Socket BOM` from their authoritative CSVs; copied the reconciled workbook to `release/05_purchasing` and `release/01_manufacturing`. All three local XLSX files have identical SHA-256 `ccfc295f1e8b834febdd5baef87cd429896b7593376b9484c1c13124ede61139`. The GitHub binary workbook still requires upload/sync.
- Keycaps remain Ktechs White-on-Black with Sublegends, S$35 listing, 143 Cherry-profile PBT dye-sublimated keys. Seller page does not expose a key-by-key 1U layout proving the exact 20 required legends; candidate only. Adapter remains unresolved: regulated 8 V DC, ≥1 A, centre-positive, exact 5.5 × 2.0 mm plug for CUI PJ-102A. No 2.1/2.5 mm substitute accepted.
- Active schematic/PCB files unchanged. Assembly remains sockets only, no IC chips; U3 ZIF is owner-supplied. No order or payment made.
- Disposition: first-prototype candidate, not production-approved and not turnkey-assembly-ready. Open gates: factory preview, 46 LCSC code gaps (if turnkey desired), U5 post diameter, exact adapter, 20-keycap coverage, printed case fit/strength and first-article electrical/thermal tests.


## Scheduled engineering verification — 13 Dec 2026, 11:13 SGT

- Reopened PCBKit project `pvooy7m2oxmlqdp6v` and confirmed active root schematic/PCB identity is unchanged: `board.kicad_sch` SHA-256 `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`; `board.kicad_pcb` SHA-256 `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`.
- Fresh explicit PCBKit schematic ERC: no syntax problems and no violations. Fresh explicit PCB DRC: no syntax problems, no DRC violations and nothing unconnected. Schematic/PCB comparison reports only H1–H4, the four intentional PCB-only mounting holes. No electrical design changes were made.
- Fresh enclosure check against explicit active root board: **36/36 checks pass**. Board 240 × 200 × 1.6 mm; base 245.7 × 205.7 × 14.1 mm; top 250 × 210 × 40 mm. Both printed pieces fit 256 mm envelope; zero detected overlaps; minimum top-to-Aavid 523002B00000G heatsink gap 2.50 mm. CAD only; printed fit, strength and thermal behaviour remain unverified.
- Reconciled an important U5 record conflict. The active PCB footprint is 24-pin THT, 2.54 mm pitch, 15.24 mm row spacing, 1.6 mm pad / 0.8 mm drill. DigiKey listing for CNC Tech 245-24-1-06 (SKU 1175-2554-ND) confirms THT kinked pins and 3.15 mm post length, but does not publish post diameter. Therefore this is a **candidate pending dimensional confirmation**, not an approved part and not the previously stated unconditional rejection based on a Ø1.00 mm hole. Do not buy until the exact post diameter or physical sample is confirmed against the 0.80 mm finished hole. Updated GitHub `manufacturing/ASSEMBLY_SOCKET_BOM.csv` accordingly; commit: `79184025bddf50f24762f60e14dae70de56fb220`.
- The local PCBKit purchasing workbook had an obsolete U5 inventory-note SKU (1175-1480-ND). Corrected the note to 1175-2554-ND and retained the 0.80 mm post-diameter hold. The three local workbook copies (purchasing, release/01_manufacturing, release/05_purchasing) are identical, SHA-256 `c462196797a546cf49a71ac0e57e49c62323e9b067a9ea65eff971788670020c`. The GitHub workbook archive is a split/compressed 7 Dec snapshot and was not replaced in this run; its binary contents must not be assumed to match this corrected local workbook.
- Adapter remains unresolved: regulated 8 V DC, ≥1 A, centre-positive, exact 5.5 × 2.0 mm plug for CUI PJ-102A. Key legends are confirmed as 0–9, A–F, R/G/S/X; exact purchasable 1U Cherry-MX cap set/profile coverage remains unconfirmed. Do not substitute 5.5 × 2.1/2.5 mm plugs without explicit fit confirmation.
- Latest documented factory export remains a two-layer 240 × 200 mm bare-board package (10 Gerbers, 1,012 plated holes including 3 slots, 64 NPTH, 112 placements, 81 BOM lines); 46/112 placements lack JLCPCB/LCSC codes, so no turnkey assembly release. Placement/rotation preview still needs inspection.
- Prototype risks remain: modelled L7805 thermal rise (93.2 °C at 50 °C ambient in the stated scenario) and MAX7219 U6 +5 V PDN peak (3.2 Ω at 37.6 MHz versus 1.64 Ω target) require first-article temperature and rail-ripple measurements. Physical case fit/strength, clocks, UART, keypad, display and EEPROM programming/timing tests remain outstanding.
- No electrical/mechanical design files or orders were changed; no money spent. Disposition remains **first-prototype candidate only; not production-approved and not turnkey-assembly-ready**.

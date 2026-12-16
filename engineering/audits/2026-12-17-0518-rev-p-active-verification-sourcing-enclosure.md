# Rev P active verification and sourcing audit — 2026-12-17 05:18 SGT

## Baseline reviewed
- Repository: `vanderhorstconsultancy/6502-trainings-system-`, branch `main`; branch head before this audit: `e63d2c25c319c6970c566dc65415577dbc2f83bc`.
- PCBKit project: `pvooy7m2oxmlqdp6v` — 6502 Hexadecimal Microcomputer Trainer, Single Board Rev P.
- Active source files are explicitly `board.kicad_pcb` and `board.kicad_sch`; the project contains 148 PCB files including archived trials, so checks were explicitly pinned to the root board.
- Active PCB SHA-256: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`.
- Active schematic SHA-256: `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`.
- GitHub README and current PCBKit root `DESIGN.md` agree on regulated 8 V DC preferred, 9 V fallback only after headroom/thermal review, at least 1 A, centre-positive, exact 5.5 mm OD / 2.0 mm ID plug for CUI PJ-102A. Older historical status text mentioning 9 V as the normal supply is superseded. Do not use 12 V.

## Fresh active-root verification — 17 Dec 2026
- Schematic syntax: no problems. KiCad ERC: **0 violations**.
- PCB syntax: no problems. KiCad DRC: **0 violations; nothing unconnected**.
- PCBKit schematic/PCB comparison reports four PCB-only footprints: H1–H4, the four intended mechanical mounting holes at (6,194), (229,6), (6,6), (229,194) mm. Electrical DRC is clean; the cross-file comparator is not literally zero-difference.
- Enclosure check, explicitly against `board.kicad_pcb`: **ALL 36 CHECKS PASS**. Board 240 × 200 × 1.6 mm; ASA base 245.7 × 205.7 × 14.1 mm; top 250 × 210 × 40 mm; both fit the 256 × 256 × 256 mm printer envelope. 10 placed parts against 135 board solids; zero overlaps. Minimum top-to-Aavid 523002B00000G heatsink clearance 2.50 mm. Eight display sightlines, EEPROM ZIF lever, 1U keycap clearance, J3/J4/JP1, barrel-plug access, reset switch, M3 inserts/screws and assembly sequence pass. CAD only; print tolerance, strength, actual airflow and thermal performance remain untested.
- Fresh normal-detail heat analysis, 50 °C still-air scenario: U10/ST L7805ABV dissipates 1.13 W; board beneath U10 reaches 93.2 °C against an 85 °C model reference; total modelled board dissipation 2.83 W. Modelled Aavid heatsink warmest outer surface is about 93 °C. The regulator junction is hotter than the board beneath it.
- Fresh normal-detail PDN analysis: +5 V at MAX7219 U6 peaks at 3.2 Ω at 37.6 MHz versus 1.64 Ω target (1.9×); a modelled 152 mA step corresponds to 487 mV. C29 loop/package inductance is 4.6 nH and its modelled output is around 50 MHz. Nearest +5 V bypass distances include U13 28.4 mm, U3 13 mm, U9 10.8 mm, U1 9.39 mm, U8/U7 8.39 mm and U5 9.94 mm.
- Thermal and PDN figures are simulation outputs, not physical measurements. Keep both as first-article measurement items; do not alter copper or capacitors based only on this model.

## Sourcing recheck
### Keycaps
- Krome direct UK listing for “Create Your Own Custom Cherry Text Keycap” shows **£3.00 per 1U keycap**; 20 pieces imply **£60.00 before shipping/tax**. It specifies PBT, Cherry MX-style stem, UV-printed custom text, selectable R1–R4 row and individual sales. Product page: https://www.kromekeycaps.com/collections/cyo-individual-keycaps/products/create-your-own-custom-cherry-text-keycap
- Krome collection currently displays £3.60 for the same Cherry text listing; US-localized product page shows US$5.00. Therefore £60 is the direct UK product-page calculation, not a confirmed Singapore checkout total. Shipping to Singapore, tax/import cost and final checkout currency remain unconfirmed.
- Custom designs are non-returnable. The supplier provides a 1–3 working-day mock-up after design submission and estimates 5–7 working days to build/dispatch after proof finalization; international shipping estimate 10–14 days.
- Required legend set remains exactly 20 × 1U: rows `0 1 2 3`, `4 5 6 7`, `8 9 A B`, `C D E F`, `R G S X`. No Shift key and no extra letters. Do not assume a uniform R3 profile is final: row sculpt/profile must be selected against the physical 4×5 keypad arrangement and supplier proof. Keep keycap BOM/order rows on HOLD pending proof and delivered quote.
- Sources: https://www.kromekeycaps.com/collections/cyo-individual-keycaps/products/create-your-own-custom-cherry-text-keycap ; https://www.kromekeycaps.com/collections/cyo-individual-keycaps ; https://www.kromekeycaps.com/en-us/products/create-your-own-custom-cherry-text-keycap

### Power adapter
- CUI PJ-102A datasheet confirms a 2.00 mm centre pin and 5.5 mm mating plug. Datasheet: https://www.rxelectronics.sg/datasheet/4c/pj-102a.pdf
- Current Singapore candidates located in this search remain unsuitable: Unicell PS090100PC04 S$10.17 is 5.5 × 2.5 mm; Robot R Us 9 V 1 A S$9.80 is 5.5 × 2.1 mm; RS PRO 124-2189 S$21.84 ex GST is 9 V 1.33 A but 5.5 × 2.1 mm. Do not use them with the existing jack.
- Adapter remains HOLD: regulated 8 V preferred (9 V only after thermal/headroom review), ≥1 A, centre-positive, exact 5.5 × 2.0 mm plug. No qualified Singapore SKU or delivered price found. Do not force 2.1/2.5 mm plugs and do not use 12 V.
- Sources: https://www.battery.com.sg/product/it/led/led-product/9v-1a-singapore-safety-mark-adapter ; https://robot-r-us.com.sg/p/9v-1a-ac-dc-power-adapter-with-barrel-connector ; https://sg.rs-online.com/web/p/ac-dc-adapters/1242189

### U5 DIP-24 socket
- E-TEC LOP-624-S083-95 remains the best known dimensional match: 24-way through-hole turned-pin socket, 2.54 mm pitch, 15.24 mm row spacing, manufacturer description says standard Ø0.8 mm PCB holes. RS Singapore currently says unavailable and may remove it from range: https://sg.rs-online.com/web/p/dil-sockets/6154967
- Do not promote a substitute based only on catalogue row-spacing metadata. Preserve the active 0.80 mm drill; CNC Tech 245-24-1-06 and SMD/8.89 mm row-spacing alternatives remain rejected. U5 stays HOLD until an exact mechanical drawing and a viable single-quantity Singapore-delivered quote are verified.

## Manufacturing and purchasing disposition
- The explicit PCB DRC is clean, but the PCBKit comparator still reports the four intended H1–H4 mechanical-only footprints. Do not bypass the export gate or issue a new factory ZIP until the comparison policy is handled explicitly; this run did not generate a new manufacturing export.
- Previous documented export figures (112 placements, 81 BOM lines, 46 placements without LCSC/JLCPCB codes) are historical, not a fresh export in this run. Factory placement/rotation preview remains mandatory.
- Existing purchasing records already specify the 8 V preferred / 9 V fallback adapter requirement and keep adapter/keycaps on hold. Existing release CSV/workbook copies and the historical order pack were inspected; no source passed enough qualification to justify changing the authoritative BOM, inventory, order list or workbook. Do not synchronize over dated historical snapshots.
- No schematic, PCB, enclosure source, BOM, supplier CSV, inventory checklist or workbook was changed. No order, payment or irreversible supplier action was taken.

## Release disposition
**Controlled first-prototype engineering candidate only — not approved for manufacture, turnkey assembly or production.**

Before a first article is considered electrically/mechanically validated, measure U10/heatsink/PCB/case temperatures at full load using the intended 8 V input; measure +5 V ripple at U6 with all eight displays active; verify CPU and ACIA clocks, UART levels, keypad, display and EEPROM CE/OE/WE timing and full-image readback; print and physically inspect the ASA case, mounting, switch/keycap fit and heatsink exposure. Inspect factory Gerber and placement/rotation previews before any fabrication/assembly order.

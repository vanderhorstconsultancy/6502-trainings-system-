# Rev P active-board, thermal/PDN and sourcing audit — 16 Dec 2026, 21:15 SGT

## Active source and verification

PCBKit project: `pvooy7m2oxmlqdp6v` (Single Board Rev P). The active source is the project-root `board.kicad_pcb` and `board.kicad_sch`, not any archived or release-copy board.

SHA-256 at this audit:
- `board.kicad_pcb`: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`
- `board.kicad_sch`: `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`
- `DESIGN.md`: `05bc7489af0200f5e7166a81bb84c07a06c2a78c028febd1c28be2583fe02217`

Fresh checks:
- KiCad schematic syntax: clean; ERC: zero violations.
- KiCad PCB syntax: clean; DRC: zero violations; zero unconnected pads.
- PCBKit schematic/PCB parity wrapper reports only four PCB-only mounting-hole footprints H1–H4 at (6,6), (229,6), (6,194), (229,194) mm. These are intentional mechanical holes; the parity wrapper therefore returns an error even though the electrical DRC is clean. Keep this distinction in release notes.
- `scripts/verify_rev_p_current.py`: PASS, including two-layer outline, direct 1 MHz CPU clock, ACIA /4 clock, EEPROM write-protect, power path, TTL UART, and 40 passive/fuse plated-through-hole checks.
- `scripts/check_decode.py`: PASS for all 65,536 addresses (32,768 SRAM; 32,750 ROM; 16 VIA; 2 ACIA).
- Explicit enclosure check against `board.kicad_pcb`: ALL 36 CHECKS PASS. Board 240 x 200 x 1.6 mm. ASA base 245.7 x 205.7 x 14.1 mm; top 250 x 210 x 40 mm; both fit 256 x 256 x 256 mm envelope. Ten placed parts against 135 board solids, zero overlaps. Minimum top-to-Aavid 523002B00000G clearance 2.50 mm. Display sightlines, ZIF lever, connectors, 1U keycap envelope, barrel plug and M3 hardware/assembly checks pass. This is CAD only; printed fit, strength, tolerances and airflow remain untested.

## Fresh thermal and PDN analysis — keep both OPEN

PCBKit heat model, 50 C still-air scenario:
- U10 ST L7805ABV dissipates 1.13 W.
- Board under U10: 93.2 C (model reference 85 C); modelled heatsink warmest surface about 93 C.
- D1 board region: 69.6 C; U6: 66.4 C.
- These are model predictions, not measurements. Do not close the thermal hold. Measure regulator, heatsink, nearby PCB and ASA case temperatures under full display load with the intended adapter.

PCBKit supply-impedance model:
- +5 V at MAX7219 U6 peaks at 3.2 ohm around 37.6 MHz against a 1.64 ohm target (1.9x).
- A 152 mA modelled U6 load step corresponds to 487 mV.
- C29's modelled resonance is around 50 MHz; several logic-IC decouplers are 8.39–28.4 mm from their loads.
- Keep the +5 V PDN hold OPEN. Measure ripple at U6 under a full eight-display test pattern before extended operation. The model is not a bench measurement.

## U5 DIP-24 socket — first genuinely dimensionally qualified candidate

The previous CNC Tech 245-24-1-06 remains rejected: its drawing requires a 1.00 mm hole, while the active board drill is 0.80 mm. Do not buy it or enlarge the holes.

New candidate: **E-TEC LOP-624-S083-95**.
- Manufacturer catalogue specifies 24 contacts, 15.24 mm row spacing, 2.54 mm pitch and recommends Ø0.8 mm PCB drilling.
- RS Singapore listing confirms through-hole, 15.24 mm row width, 24 contacts and Ø0.8 mm hole compatibility, but currently says unavailable / removal from range.
- Enrgtech lists a tube quantity of 18 at £5.05 each: £90.90 ex VAT before international shipping/taxes. This is not a Singapore landed quotation and is a costly minimum for one board.
- Status: **dimensionally qualified for the current 0.80 mm drill; commercial sourcing HOLD**. Keep one socket in the assembly BOM as required, but do not place an order until a practical quantity/landed quote is found. If a tube is considered, 17 pieces would be surplus. Do not silently change the PCB footprint or hole size.

Manufacturer datasheet: https://www.e-tec.com/v5/documents/pdfs/precision-ic-socket/IC_DIP%20sockets%20-%20LOP-SLP%20-%20low%20profile.pdf
RS Singapore: https://sg.rs-online.com/web/p/dil-sockets/6154967
Enrgtech quantity/price: https://enrgtech.co.uk/product/dil-sockets/ET14136318/LOP-624-S083-95

## Keycaps — improved direct custom option

Krome's current **Create Your Own Custom Cherry Text Keycap** listing is £3.00 per cap. For 20 individual 1U caps, the listed subtotal is **£60 before shipping**.
- 1U Cherry profile, PBT, Cherry MX-style stem, UV-printed custom text.
- R1, R2, R3 and R4 row heights selectable; international shipping is 10–14 days after dispatch according to the listing.
- For this 4 x 5 orthogonal matrix, a uniform row-height set (R3 is a reasonable provisional choice) avoids sculpted row-height differences across the keypad. Do not place an order until Krome supplies the 20-key proof and shipping quotation.
- Exact legends and matrix order: `0 1 2 3 / 4 5 6 7 / 8 9 A B / C D E F / R G S X`. No Shift key, no extra letters, no full-word function legends.
- Custom designs with added text are non-returnable.

Krome listing: https://www.kromekeycaps.com/collections/cyo-individual-keycaps/products/create-your-own-custom-cherry-text-keycap

The earlier Ktechs S$35 143-key set remains an alternative only; its exact 20 required 1U legend inventory has not been proven. The Krome option is a better direct-match candidate, not yet an approved purchase.

## Adapter — still no qualified SKU

The active design requirement remains regulated 8 V DC preferred (9 V fallback only after thermal/headroom review), at least 1 A, centre-positive, 5.5 mm OD x 2.00 mm ID plug for the existing CUI PJ-102A. Manufacturer datasheet confirms a 2.0 mm centre pin and 5.5 mm mating plug.

Current Singapore examples are not compatible:
- Unicell PS090100PC04: S$10.17, 9 V / 1 A / centre-positive, but 5.5 x 2.5 mm plug.
- Robot R Us: S$9.80, 9 V / 1 A / centre-positive, but 5.5 x 2.1 mm plug.
- Neither is a fit for PJ-102A. Do not force a 2.1 or 2.5 mm plug and do not use 12 V.

PJ-102A datasheet: https://www.micro-processor.sg/parts-file/4c-pj-102a.pdf
Unicell: https://www.battery.com.sg/product/it/led/led-product/9v-1a-singapore-safety-mark-adapter
Robot R Us: https://robot-r-us.com.sg/p/9v-1a-ac-dc-power-adapter-with-barrel-connector

## Purchasing/workbook consistency and release state

- Four current workbook copies (`purchasing/`, `release/01_manufacturing/`, `release/04_order_pack/`, `release/05_purchasing/`) are byte-identical at SHA-256 `e7a4d1005b9dc0f9d07d646c119feef69dcdc07af9b25a6a0f708ee1792599b3`; each has six sheets including `Assembly Socket BOM` and 128 inventory rows. The dated 7 Dec and 9 Dec workbook files are historical snapshots with different hashes; do not treat them as the live workbook.
- No BOM, order list, inventory or workbook rows were changed in this audit because the E-TEC candidate still lacks a Singapore landed quote and the Krome keycaps still lack a proof/shipping quote. The old CNC rejection remains correct; add E-TEC/Krome as held candidates in the next coordinated purchasing update, not as approved buys.
- Existing factory package is a bare-board package, not turnkey assembly. 46 of 112 placement entries still lack JLCPCB/LCSC codes and factory placement/rotation preview is required before any assembly order.
- The current release copies of PCB and enclosure files must still be hash-compared to the active root source before being reused. No new Gerber/placement package was generated in this run.
- Physical first-article tests remain mandatory: U10 thermal behaviour, U6 5 V ripple, CPU/ACIA clock and UART, keypad/display operation, EEPROM CE/OE/WE timing and complete readback, and printed ASA case fit/strength.

**Disposition: Rev P remains an engineering candidate for a controlled first prototype, not manufacturing-approved or production-ready. No orders, payments or supplier commitments were made.**

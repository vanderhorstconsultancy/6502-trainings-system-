# Rev P engineering and sourcing audit — 15 Dec 2026, 22:19 SGT

## Scope and source state
- Re-read GitHub `main` status and README, then reopened PCBKit project `pvooy7m2oxmlqdp6v` (6502 Hexadecimal Microcomputer Trainer — Single Board Rev P).
- Active root files are `board.kicad_sch`, `board.kicad_pcb`, and `DESIGN.md`; SHA-256 values remain:
  - schematic: `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`
  - PCB: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`
  - DESIGN: `05bc7489af0200f5e7166a81bb84c07a06c2a78c028febd1c28be2583fe02217`
- No electrical design files were modified.

## Fresh KiCad checks
- `board.kicad_sch`: syntax clean; KiCad ERC reports zero violations.
- `board.kicad_pcb`: syntax clean; KiCad DRC reports zero violations and nothing unconnected.
- PCBKit's schematic/PCB comparator still reports four PCB-only footprints: H1 at (6,194), H4 at (229,6), H3 at (6,6), H2 at (229,194) mm. These are the four intentional mechanical mounting holes. Record electrical DRC as clean, but do not describe the full cross-file comparator as clean.

## Fresh enclosure check
- Explicit check against `board.kicad_pcb`: ALL 36 checks pass.
- Board 240 x 200 x 1.6 mm; ASA base 245.7 x 205.7 x 14.1 mm; ASA top 250 x 210 x 40 mm; both fit 256 x 256 x 256 mm printer envelope.
- No overlaps across 10 placed parts and 135 board solids. Minimum top-to-Aavid 523002B00000G heatsink clearance is 2.50 mm. Display sightlines (8/8), ZIF lever, keypad, J3/J4/JP1 access, barrel plug access, reset button and M3 insert/screw checks pass.
- CAD evidence only. Physical fit, FDM tolerances, strength, airflow and temperature remain unverified.

## Fresh heat and PDN analysis
- Heat: U10/ST L7805ABV dissipates 1.13 W; board beneath U10 reaches 93.2 C in the 50 C still-air model, above the 85 C reference. Modelled heatsink warmest outer surface is about 93 C. This is not a measured junction temperature.
- PDN: +5V at MAX7219 U6 peaks at 3.2 ohm at 37.6 MHz against 1.64 ohm target (1.9x); modelled 152 mA load step corresponds to 487 mV.
- Decoupling distance flags include U1 9.39 mm, U8 8.39 mm, U9 10.8 mm, U7 8.39 mm, U13 28.4 mm, U3 13 mm and U5 9.94 mm to nearest +5V capacitor.
- Keep thermal and PDN OPEN. These are model results; first article requires U10/heatsink/PCB/case temperature logging and U6 5 V ripple measurement under full display load. Do not make an unvalidated copper or component change.

## Workbook and enclosure-release consistency
- Rehashed all four current six-sheet purchasing workbooks: `purchasing/`, `release/01_manufacturing/`, `release/04_order_pack/`, and `release/05_purchasing/`. All four are byte-identical SHA-256 `e7a4d1005b9dc0f9d07d646c119feef69dcdc07af9b25a6a0f708ee1792599b3`.
- Current enclosure output and `release/03_enclosure` copies are byte-identical for base/top STL, base/top STEP, both 3MF plates, report.json and manifest.json. No enclosure release replacement is justified.
- This does not verify the GitHub binary workbook sync; that remains outstanding.

## Adapter sourcing recheck (public listings checked 15 Dec 2026)
- Active authoritative `DESIGN.md` lines 10, 32, 36, 53 and 82–84 specify regulated 8 V DC preferred, 9 V fallback only after thermal/headroom review, at least 1 A, centre-positive, exact 5.5 mm OD / 2.0 mm ID plug for CUI PJ-102A. Do not use 12 V or force 2.1/2.5 mm plugs.
- New 8 V / 1 A candidate Jex Electronics PA8V1A is explicitly regulated and centre-positive but has a 5.5 x 2.1 mm plug and is out of stock: reject for this jack. Listing: https://www.jex-electronics.com/pa8v1a.html
- RS Singapore's current catalogue search surfaced 5 V/10 V/12 V and other outputs, but no exact 8 V, 1 A, 5.5 x 2.0 mm qualified SKU. Example 5 V listing is S$7.75 ex GST and has a 2.1 mm plug, so it is not a substitute: https://sg.rs-online.com/web/p/ac-dc-adapters/1753297
- No adapter promoted to BOM/order list. Continue to require exact voltage, current, polarity, plug inner diameter, regulation and local safety compliance evidence.

## Keycaps and U5
- Keycap legend map remains exactly 20 single-legend 1U caps: `0–9, A–F, R, G, S, X`; no Shift key or extra legends. Prior Yuzu option has a stated standard MX cross mount but currency/landed Singapore price and full custom proof remain outstanding; Thockfactory 24-key listing still needs supplier confirmation that every supplied key is 1U and MX compatible. No supplier option is promoted to approved purchasing BOM.
- U5 DIP-24 ZIF remains HOLD. ARIES 24-6554-11 through-hole footprint geometry is promising, but termination-post diameter/finished-hole compatibility with the existing 0.80 mm drill is not established. Do not buy or enlarge the drill. Prior SMD/8.89 mm catalogue candidates remain rejected.

## Remaining manufacturing gates
- GitHub binary workbook synchronization.
- 46 of 112 factory placements still lack JLCPCB/LCSC part codes; factory placement/rotation preview remains required. No new fabrication export generated.
- Resolve U5 socket fit and exact adapter; obtain a physical keycap sample/proof.
- Physical first-article tests: CPU/ACIA clocks, UART levels, keypad, MAX7219 displays, EEPROM timing and full-image readback, 5 V ripple, regulator/heatsink/case temperatures, enclosure fit and strength.

## Disposition
First-prototype engineering candidate only. Not approved for manufacture or turnkey assembly. No orders, payments, supplier contact, printing or irreversible changes were made in this run.

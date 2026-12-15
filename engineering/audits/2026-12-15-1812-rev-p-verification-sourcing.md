# Rev P engineering and sourcing audit — 15 December 2026, 18:12 SGT

## Baseline and active design
- Re-read GitHub `main`, `REV_P_STATUS.md`, latest 17:19 audit and commit history. Latest observed HEAD before this run: `91a9c45147041cd711b45ff470c252d698fcb209`.
- PCBKit project list confirms active project `pvooy7m2oxmlqdp6v`, Single Board Rev P. Explicit active root files are `board.kicad_sch` and `board.kicad_pcb`; no archived board was substituted.
- Root SHA-256 unchanged: schematic `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`; PCB `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`; DESIGN.md `05bc7489af0200f5e7166a81bb84c07a06c2a78c028febd1c28be2583fe02217`.

## Fresh checks
- Explicit schematic check: syntax clean, KiCad ERC zero violations.
- Explicit PCB check: syntax clean, KiCad DRC zero violations and nothing unconnected. PCBKit wrapper still returns a comparator error for four PCB-only mechanical mounting footprints H1–H4 at (6,194), (229,6), (6,6), (229,194) mm. Electrical DRC is clean; full schematic/PCB comparator is not clean.
- Enclosure check explicitly selected `board.kicad_pcb` because the project contains 148 boards including archived trials. All 36 mechanical checks PASS: board 240 x 200 x 1.6 mm; ASA base 245.7 x 205.7 x 14.1 mm; top 250 x 210 x 40 mm; both fit 256 mm envelope; zero overlaps across 10 placed parts and 135 board solids; minimum top-to-Aavid 523002B00000G clearance 2.50 mm; displays, ZIF lever, connectors, 1U keycap envelope, barrel access, reset switch and M3 hardware/assembly checks pass. CAD only; physical fit, strength, tolerances and airflow remain untested.
- Fresh heat model (50 C still air): U10/ST L7805ABV board-under-part 93.2 C at 1.13 W (85 C model reference); modelled heatsink surface about 93 C. Fresh PDN: +5V at U6/MAX7219 peaks 3.2 ohm at 37.6 MHz vs 1.64 ohm target; modelled 152 mA step gives 487 mV. Keep thermal and PDN OPEN; these are model results, not bench measurements.

## Enclosure release artifact comparison
- Fresh `enclosure/out` base/top STL and both 3MF plate files are byte-identical to `release/03_enclosure` copies; base/top STEP files also match. `manifest.json` and `report.json` are byte-identical.
- `build.json` differs only in run-specific metadata: build key, elapsed seconds and started timestamp. It does not indicate a geometry mismatch. No enclosure files needed replacement this run.

## U5 socket qualification
- Fresh PCBKit catalogue search again returned nominal DIP-24/15.24 mm parts. Detailed XKB X5621FV-2X12-C1524D7430 record (LCSC C2684765, stock 617, $0.738) maps to `DIP-24_W8.89mm_SMDSocket_LongPads`, with SMD pads; reject despite catalogue metadata.
- ARIES 24-6554-11 library footprint is genuinely through-hole and nominally 15.24 mm row spacing / 2.54 mm pitch. However the manufacturer's termination-post diameter and required finished-hole size have not been verified against the active 0.80 mm drill. Keep HOLD; no footprint/drill/BOM change.

## Adapter and keycaps — current public listings checked 15 Dec 2026
- Adapter: no qualified SKU found for the current design requirement: regulated 8 V DC preferred, 9 V fallback only after thermal/headroom review, at least 1 A, centre-positive, exact 5.5 mm OD / 2.0 mm ID plug for CUI PJ-102A. Do not substitute 2.1/2.5 mm plugs or 12 V. No BOM promotion.
- Yuzu custom keycap configurator publishes $1.10/u for sets under 45u; 20 x 1u arithmetic is $22 before shipping/tax. Currency is not clear on the captured page and it does not explicitly confirm MX cross stem. Candidate only; confirm MX stem, profile, exact legends, currency and shipping. https://yuzukeycaps.com/custom-keycaps
- Thockfactory has a custom Cherry-profile five-key 1U set listing at $9.99; four sets would be $39.96 before shipping/tax if the configurator permits four independently specified matching sets. It is a stronger explicit Cherry-profile lead but the required 20 legends, MX cross compatibility and currency/landed price still need confirmation. https://thockfactory.com/sg/products/custom-keycaps-1upkeyboards-1upocarina-1x
- Growerks' page describes event/clicker keycaps and 2D printing from $1–2/pc; it does not establish mechanical MX cross-stem base-cap compatibility. https://growerks.com.sg/custom-clickers-keycaps-singapore/
- Exact key legend map unchanged: twenty single-legend 1U keys `0–9, A–F, R, G, S, X`; no Shift or extra legends.

## Purchasing consistency and disposition
- Four current local six-sheet workbook copies (purchasing, release/01_manufacturing, release/04_order_pack, release/05_purchasing) reopened and byte-identical SHA-256 `e7a4d1005b9dc0f9d07d646c119feef69dcdc07af9b25a6a0f708ee1792599b3`. This does not resolve GitHub binary workbook synchronization.
- No BOM, order-list CSV, inventory checklist, workbook, schematic, PCB, enclosure source or manufacturing output changed. No export generated because full comparator remains non-clean. No orders, payments, supplier contact or print jobs.
- 46/112 factory placements still lack JLCPCB/LCSC codes; placement/rotation review remains open. Physical first-article checks remain CPU/ACIA clocks, UART levels, keypad, displays, EEPROM timing/readback, 5 V ripple, regulator/heatsink/case temperatures and printed case fit/strength.
- Disposition: first-prototype engineering candidate only; not approved for manufacture or ordering.

# Rev P engineering and sourcing run — 15 Dec 2026, 12:11 SGT

## State reviewed
- Reopened active PCBKit project `pvooy7m2oxmlqdp6v` (Single Board Rev P), and reviewed GitHub `main` status plus the prior 11:14 audit before making changes.
- Active root files are `board.kicad_sch` and `board.kicad_pcb`; no design-source edits were made.
- Fresh SHA-256: schematic `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`; PCB `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`; `DESIGN.md` `05bc7489af0200f5e7166a81bb84c07a06c2a78c028febd1c28be2583fe02217`.

## Fresh active-design checks
- Schematic syntax clean; KiCad ERC: zero violations.
- PCB syntax clean; KiCad DRC: zero violations and nothing unconnected.
- PCBKit's combined PCB/schematic comparator still reports exactly four PCB-only mounting footprints: H1 (6,194), H4 (229,6), H3 (6,6), H2 (229,194) mm. These are the intended mechanical mounting holes; record electrical DRC as clean but full comparator parity as not clean.
- Explicit enclosure check against root `board.kicad_pcb`: **ALL 36 CHECKS PASS**. Board 240 x 200 x 1.6 mm. ASA base 245.7 x 205.7 x 14.1 mm; top 250 x 210 x 40 mm; both fit the 256 x 256 x 256 mm printer envelope. No overlaps across 10 placed parts and 135 board solids. Minimum roof-to-Aavid 523002B00000G clearance is 2.50 mm. ZIF lever, eight display sightlines, keypad envelope, connectors, barrel plug access, reset switch and M3 inserts/screws pass CAD checks. Physical print fit, strength, tolerance, airflow and thermal behaviour remain untested.

## Fresh thermal and power-integrity analysis
- Active root board, normal-detail heat and PDN analysis, 50 °C still-air scenario:
  - U10 / ST L7805ABV dissipates 1.13 W; board beneath it reaches 93.2 °C against the model's 85 °C reference. Modelled heatsink outer surface reaches about 93 °C. Junction temperature is higher than the board reading.
  - +5 V at U6 / MAX7219 peaks at 3.2 Ω at 37.6 MHz against a 1.64 Ω target (1.9×). A modelled 152 mA load step corresponds to 487 mV.
  - Nearest +5 V bypass capacitors remain 8.39–28.4 mm from several logic ICs (including U1, U8, U9, U7, U13, U3 and U5).
- These are model outputs, not bench measurements. Keep thermal and PDN open. First-article test must log U10, heatsink and nearby PCB temperatures and measure U6 5 V ripple under full display load. Do not treat the model as proof of safe operating temperature.

## Sourcing review — 15 December
- Growerks' current page advertises 2D artwork printing on a standard keycap from S$1–2 per piece, with 2–4 weeks for branded 2D work. This is a starting indication, not a quote. The page does not establish Cherry-MX cross-stem compatibility, 1U mechanical keyboard blank suitability or our exact legend map. Keep as a quote/sample lead only: https://growerks.com.sg/custom-clickers-keycaps-singapore/
- Exact keycap requirement unchanged: 20 single-legend 1U MX-cross caps, `0–9, A–F, R, G, S, X`; no Shift key, secondary legends or extra letters. No supplier has confirmed the complete specification. Do not promote keycaps or the advertised price to approved BOM.
- DigiKey's current Aries 24-6554-11 listing identifies a through-hole DIP-24 ZIF, 15.24 mm row spacing and 2.54 mm post pitch; Japan listing shows ¥8,461 each and a 10-week manufacturer lead time. It does not state the termination-post diameter/finished PCB hole needed to qualify against the active 0.80 mm drill. Treat as a lead only; no footprint/drill change and no BOM promotion: https://www.digikey.jp/en/products/detail/aries-electronics/24-6554-11/27590
- Adapter remains HOLD. Active design requirement is regulated 8 V DC preferred, 9 V fallback only after thermal/headroom review, at least 1 A, centre-positive, exact 5.5 mm OD / 2.0 mm ID plug for CUI PJ-102A. No verified exact SKU found. Do not force 5.5 x 2.1/2.5 mm plugs or use 12 V. Adapter voltage and connector requirement remain subject to design-owner approval if a deliberate change is proposed.

## Purchasing files and release
- The four current PCBKit workbook copies in `purchasing/`, `release/01_manufacturing/`, `release/04_order_pack/` and `release/05_purchasing/` were re-hashed and are byte-identical: SHA-256 `e7a4d1005b9dc0f9d07d646c119feef69dcdc07af9b25a6a0f708ee1792599b3`.
- This verifies PCBKit-local copies only. GitHub binary workbook synchronization remains outstanding; no workbook, BOM, order-list CSV or inventory checklist was changed because no supplier candidate is fully qualified.
- 46 of 112 placement rows still lack JLCPCB/LCSC codes; factory placement/rotation preview remains outstanding. No new fabrication export generated because the full comparator is still non-clean and placement sourcing is incomplete.
- No orders, payments, print jobs, electrical edits or irreversible external actions.
- **Disposition: first-prototype engineering candidate only; not approved for manufacture or ordering.** Physical clock, UART, keypad, display, EEPROM timing/readback, thermal, ripple and enclosure fit/strength tests remain open.

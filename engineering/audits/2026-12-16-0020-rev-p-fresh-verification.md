# Rev P engineering verification — 16 Dec 2026, 00:20 SGT

## Scope and source state
- Reopened GitHub `main` and PCBKit project `pvooy7m2oxmlqdp6v` (Single Board Rev P). No electrical, mechanical, BOM, order-list, inventory or workbook files were edited in this run.
- Active root file SHA-256: `board.kicad_sch` e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427; `board.kicad_pcb` dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f; `DESIGN.md` 05bc7489af0200f5e7166a81bb84c07a06c2a78c028febd1c28be2583fe02217.
- Latest observed GitHub status file blob before this audit: 757fa88628c98ad05b34742cd8403e44fe31c961. Latest observed main commit: b5f482400ada4e392d2e9e8f59f5ea3615cff5a1.

## Fresh CAD checks
- Explicit KiCad schematic check: syntax clean; ERC reports no violations.
- Explicit active root PCB check: syntax clean; KiCad DRC reports no violations and nothing unconnected. PCBKit's schematic/PCB comparator reports exactly four PCB-only footprints: H1 (6,194), H2 (229,194), H3 (6,6), H4 (229,6) mm. These are the four intended mechanical mounting holes; electrical DRC is clean, but the full comparator is not clean.
- Explicit enclosure check against `board.kicad_pcb`: **36/36 checks pass**. Board 240 x 200 x 1.6 mm. ASA base 245.7 x 205.7 x 14.1 mm; top 250 x 210 x 40 mm; both fit the 256 mm printer envelope. Zero overlaps (10 placed parts vs 135 board solids); minimum top-to-Aavid 523002B00000G clearance 2.50 mm. ZIF access, all eight display sightlines, connectors, barrel access, 1U keycap envelope, reset pin and M3 hardware/assembly checks pass. This is CAD evidence only; physical print fit, strength, tolerance, airflow and heatsink mounting remain untested.
- Fresh heat/PDN analysis on the explicit active root board: at 50 C still-air scenario, U10/ST L7805ABV dissipates 1.13 W and board beneath it reaches 93.2 C (model reference 85 C); heatsink warmest surface modelled about 93 C. +5V at U6/MAX7219 peaks at 3.2 ohm around 37.6 MHz versus 1.64 ohm target; modelled 152 mA step corresponds to 487 mV. Far decoupling flags include U13 28.4 mm, U3 13 mm, U1 9.39 mm and U5 9.94 mm. These are simulations, not bench measurements. Keep thermal and PDN open pending physical temperature and full-display-load ripple tests.

## Sourcing status
- **Adapter remains HOLD.** Fresh Singapore RS catalogue review returned standard barrel adapters with 2.1 mm plugs; no verified regulated 8 V preferred / conditional 9 V, >=1 A, centre-positive supply with exact 5.5 x 2.0 mm plug for CUI PJ-102A. Example RS listings include 10 V/1.25 A at S$19.09 ex GST (2.1 x 5.5 mm) and 9 V/2.5 A at S$49.69 ex GST (2.1 x 5.5 mm); neither is mechanically compatible. Do not substitute 2.1/2.5 mm plugs or use 12 V. Sources: https://sg.rs-online.com/web/c/power-supplies-transformers/power-supplies/ac-dc-adapters/ and https://sg.rs-online.com/web/c/power-supplies-transformers/power-supplies/ac-dc-adapters/?pn=8.
- **Keycaps remain HOLD.** Yuzu's current configurator publishes $1.10 per 1U for sets below 45U; twenty 1U caps arithmetic to $22 before shipping/tax. The page supports per-key profile, colours and legends and photo approval before dispatch, but this search result does not state currency or prove the exact MX stem, all-1U physical base and required legend proof. Treat as quote/proof candidate only, not approved purchasing. Required legends remain exactly `0–9, A–F, R, G, S, X` (20 x 1U; no Shift or extra legends). Source: https://yuzukeycaps.com/custom-keycaps.
- **U5 remains HOLD.** PCBKit parts-library search for DIP-24 through-hole 15.24 mm / 2.54 mm socket returned no fully qualified match. ARIES 24-6554-11 is the nearest listed DIP24-600 ZIF candidate, but its termination-post diameter and recommended finished-hole tolerance are still not established against the active 0.80 mm drill. Do not buy the rejected CNC Tech 245-24-1-06 or enlarge the drill without an approved design change.

## Purchasing artifact consistency
- Rehashed all four current local six-sheet workbooks: `purchasing/`, `release/01_manufacturing/`, `release/04_order_pack/`, `release/05_purchasing/`. All are byte-identical SHA-256 `e7a4d1005b9dc0f9d07d646c119feef69dcdc07af9b25a6a0f708ee1792599b3`.
- This confirms local-copy consistency only; GitHub binary workbook synchronization remains outstanding. No workbook or purchasing-list change was justified because no new component passed qualification.
- Existing 46/112 placements without JLCPCB/LCSC codes and factory placement/rotation review remain open. No new fabrication export was generated.

## Disposition
First-prototype engineering candidate only; not manufacturing-approved. Physical thermal, 5 V ripple, clock/UART, keypad/display, EEPROM timing/readback and printed enclosure fit/strength tests remain required. No orders, payments, supplier contact, PCB edits, printing or other irreversible actions were performed.

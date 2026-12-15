# Rev P engineering verification — 15 Dec 2026, 15:16 SGT

## Starting state
- Re-read `REV_P_STATUS.md` and the previous 14:19 audit from GitHub `main`; confirmed PCBKit active project `pvooy7m2oxmlqdp6v` (Single Board Rev P).
- Active root files and SHA-256 remain unchanged: schematic `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`; PCB `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`; DESIGN `05bc7489af0200f5e7166a81bb84c07a06c2a78c028febd1c28be2583fe02217`.

## Fresh active CAD checks
- Explicit root schematic check: no syntax problems; KiCad ERC reports zero violations.
- Explicit root PCB check: no syntax problems; KiCad DRC reports zero violations and nothing unconnected. The combined PCBKit wrapper still exits with a comparator error because the PCB contains four PCB-only mounting footprints H1–H4 at (6,194), (229,6), (6,6), (229,194) mm. Record electrical DRC as clean; full schematic/PCB comparator is not clean for those mechanical-only footprints.
- Explicit enclosure check against `board.kicad_pcb`: **all 36 checks PASS**. Board 240 x 200 x 1.6 mm. ASA base 245.7 x 205.7 x 14.1 mm and top 250 x 210 x 40 mm, both within 256 x 256 x 256 mm envelope. Zero overlaps; minimum top-to-Aavid 523002B00000G clearance 2.50 mm. Displays, ZIF lever, keypad, connectors, barrel plug, reset switch, M3 inserts/screws and assembly sequence pass CAD checks. Physical print tolerance, fit, strength, airflow and thermal performance remain untested.
- Compared current `enclosure/out` exports with `release/03_enclosure`: source `enclosure.py` is byte-identical; report.json and all current base/top STL and two 3MF plate files are byte-identical between generated output and release package. The current build.json differs by build metadata only. This establishes that the packaged geometry files match the currently generated geometry; it does not certify physical printing or case strength.

## Fresh thermal and PDN analysis
- At 50 °C still-air scenario, board under U10/ST L7805ABV reaches 93.2 °C at 1.13 W (model reference 85 °C); heatsink outer surface modelled about 93 °C. This is simulation, not a measurement; keep thermal HOLD and measure regulator/heatsink/PCB/case temperatures under full load.
- +5V at U6/MAX7219 peaks at 3.2 Ω at 37.6 MHz versus 1.64 Ω target (1.9x); modelled 152 mA step corresponds to 487 mV. Several IC decouplers are 8.39–28.4 mm away. Keep PDN OPEN; measure 5 V at U6 under full-display load.

## Sourcing recheck
- U5 PCBKit parts search returned CONNFLY DS1009-24AT1WX-0A2 (C72120) and XFCN IC254V-12-24-0743-P1524 (C2874015) as nominal 15.24 mm DIP-24 candidates. Earlier inspection of their actual library footprints showed SMD pads/8.89 mm row spacing, not the required through-hole 15.24 mm geometry. Reject both for this board. ARIES 24-6554-11 remains a real through-hole ZIF lead, but public distributor data lists pitch/row spacing/post length and not the actual termination-post diameter needed to qualify against the existing 0.80 mm drill. DigiKey Japan listing at time checked: ¥8,461 each, stated 10-week standard lead time. U5 remains HOLD; do not enlarge drills or promote any candidate to BOM.
- Adapter remains unresolved: regulated 8 V DC preferred, 9 V only as conditional fallback after thermal/headroom review, >=1 A, centre-positive, exact 5.5 mm OD / 2.0 mm ID plug for CUI PJ-102A. No exact supplier SKU verified. Do not substitute 2.1/2.5 mm plugs or 12 V.
- Growerks current page advertises 2D artwork printing from S$1–2 per key and 2–4 weeks for branded 2D printing; its page does not establish that the base caps are MX-cross mechanical 1U caps or confirm the exact 20-key legend map. Treat price as indicative, not quotation. Required set remains exactly `0–9, A–F, R, G, S, X`, single legend per 1U key; no Shift key or extra legends.

## Purchasing and release
- Current four local workbook copies were previously confirmed byte-identical (SHA-256 `e7a4d1005b9dc0f9d07d646c119feef69dcdc07af9b25a6a0f708ee1792599b3`); this run did not change workbook or purchasing CSVs. GitHub binary workbook reconciliation remains open.
- 46/112 factory placements still lack JLCPCB/LCSC codes; factory placement/rotation review remains outstanding. No new fabrication export generated.
- No schematic, PCB, BOM, CSV, inventory, workbook or enclosure source changed. No order, payment, supplier contact or print job.
- Disposition: first-prototype engineering candidate only, not approved for manufacture or ordering. Physical first-article checks still include clocks, UART levels, keypad, displays, EEPROM timing/readback, U10 thermal behaviour, U6 5 V ripple and enclosure fit/strength.

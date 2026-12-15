# Rev P engineering and sourcing audit — 15 Dec 2026, 20:12 SGT

## Active project and file integrity
- PCBKit project list confirms active project `pvooy7m2oxmlqdp6v`, “6502 Hexadecimal Microcomputer Trainer — Single Board Rev P”.
- Active root files inspected in the project sandbox. SHA-256 unchanged: `board.kicad_sch` e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427; `board.kicad_pcb` dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f; `DESIGN.md` 05bc7489af0200f5e7166a81bb84c07a06c2a78c028febd1c28be2583fe02217. No electrical/design source edits.
- Fresh KiCad schematic check: syntax clean; ERC zero violations.
- Fresh PCB check: syntax clean; KiCad DRC zero violations and nothing unconnected. PCBKit cross-file comparison still reports four PCB-only mounting footprints H1–H4 at (6,194), (229,6), (6,6), (229,194) mm. These are the intentional mechanical holes; electrical DRC is clean, but full schematic/PCB comparator is not clean.

## Fresh enclosure verification
- Explicitly checked `board.kicad_pcb` (not an archived board): ALL 36 checks PASS.
- Board 240 × 200 × 1.6 mm. ASA base 245.7 × 205.7 × 14.1 mm; top 250 × 210 × 40 mm. Both fit 256 × 256 × 256 mm envelope.
- Zero overlaps across 10 placed parts and 135 board solids. Minimum roof-to-Aavid 523002B00000G heatsink gap 2.50 mm. Keypad 1U cap clearance, eight display sightlines, EEPROM ZIF lever, connectors/barrel plug, reset switch and four M3 inserts/screws pass CAD checks.
- CAD only: print tolerances, physical assembly, strength, airflow and thermal behaviour are not validated. No new STL/STEP/3MF release export was generated in this run.

## Fresh thermal and PDN analysis
- U10/ST L7805ABV: 1.13 W modelled dissipation; board beneath regulator 93.2 °C in 50 °C still-air scenario, above 85 °C model reference. Model also predicts heatsink outer surface around 93 °C. This is a simulation, not a junction-temperature measurement.
- +5 V at MAX7219 U6 peaks at 3.2 Ω around 37.6 MHz versus 1.64 Ω target (1.9×); modelled 152 mA load step corresponds to 487 mV. Several decouplers are remote from loads (e.g. U13 28.4 mm; U3 13 mm; U1 9.39 mm).
- Thermal and PDN remain OPEN. First article needs temperature logging at U10/heatsink/nearby PCB and oscilloscope ripple measurement at U6 with all displays loaded. Do not infer safe continuous operation from this model.

## New sourcing findings
- Thockfactory's Singapore-region “Custom Keycaps for NovelKeys NK20” page currently lists S$18.99, in stock, configurable legends and a 20-cap Mixed/Cherry profile layout: https://thockfactory.com/sg/products/custom-keycaps-novelkeys-nk20 . This is a useful exact-count lead, but its published size map is mixed: it includes 2U keys and other non-1U sizes. The enclosure/PCB keypad check requires standard 1U (18 mm) caps. Therefore it is NOT a qualified set for this keypad unless the seller confirms a fully 1U custom map and MX cross-stem fit. Do not add it to the purchasing BOM yet.
- Growerks' current page advertises standard-keycap 2D artwork from S$1–2 per piece and 2–4 weeks for 2D work: https://growerks.com.sg/custom-clickers-keycaps-singapore/ . It does not establish MX cross-stem, 1U dimensions or our exact 20 legends. Starting price only, not a quote.
- Yuzu previously advertised $1.10 per 1U custom keycap and stated MX cross compatibility, but currency/landed Singapore price and the exact 20-key proof remain unconfirmed. No custom set has been qualified.
- Exact legends remain 20 single-legend keys: 0–9, A–F, R, G, S, X. No Shift key or additional legends.
- Fresh PCBKit parts-library search for a DIP-24 through-hole ZIF socket did not identify a qualified match. ARIES 24-6554-11 remains the only plausible current mechanical lead, but exact termination-post diameter and required finished-hole compatibility with the existing 0.80 mm drill are still not proven. Do not buy or enlarge drills.
- No qualified power adapter found. Active specification remains regulated 8 V DC preferred, 9 V fallback only after thermal/headroom review, ≥1 A, centre-positive, exact 5.5 mm OD / 2.0 mm ID plug for CUI PJ-102A. Do not use 12 V or force 2.1/2.5 mm plugs. Current Singapore adapter catalogue results did not verify a matching 8 V/9 V SKU with the exact plug: https://sg.rs-online.com/web/c/power-supplies-transformers/power-supplies/ac-dc-adapters/ . No adapter price can be approved.

## Purchasing/release consistency
- Project shell confirms four current local purchasing workbooks exist: purchasing/, release/01_manufacturing/, release/04_order_pack/, release/05_purchasing/. Earlier byte-identical six-sheet SHA-256 was e7a4d1005b9dc0f9d07d646c119feef69dcdc07af9b25a6a0f708ee1792599b3; this run did not re-open/rehash workbook contents, so do not claim a new consistency verification.
- GitHub binary workbook synchronization remains open. 46/112 factory placements still lack JLCPCB/LCSC codes; factory placement/rotation preview remains required. No BOM, supplier order CSV, inventory checklist or workbook was changed because no new candidate passed mechanical/electrical qualification.
- Fabrication export was not generated: cross-file comparator still flags H1–H4. No purchase, payment, supplier contact, order submission or print job.

## Disposition
First-prototype engineering candidate only; not approved for manufacture or ordering. Outstanding: U5 drill/post qualification, exact adapter, fully 1U MX keycap set and proof of 20 legends, GitHub workbook binary sync, missing factory codes, placement/rotation review, physical thermal/PDN and functional first-article tests.

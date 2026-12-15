# Rev P engineering run — 15 Dec 2026, 23:14 SGT

## Scope and starting state
- Re-read GitHub main `REV_P_STATUS.md` and `README.md` before work; reopened PCBKit project `pvooy7m2oxmlqdp6v` (Single Board Rev P).
- No electrical, mechanical, BOM, workbook or purchasing files were modified in PCBKit during this run.

## Fresh active-root verification
- `board.kicad_sch`: syntax clean; KiCad ERC reports zero violations.
- `board.kicad_pcb`: syntax clean; KiCad DRC reports zero violations and nothing unconnected. PCBKit wrapper returns an error after reporting the four schematic/PCB comparison extras: PCB-only mounting-hole footprints H1–H4 at (6,194), (229,6), (6,6), (229,194) mm. Thus record DRC as clean, but the full cross-file comparator is not clean.
- Active board enclosure check: ALL 36 checks pass. Board 240 x 200 x 1.6 mm; ASA base 245.7 x 205.7 x 14.1 mm; top 250 x 210 x 40 mm; both fit 256 x 256 x 256 mm envelope. Zero overlaps across 10 placed parts and 135 board solids. Minimum top-to-Aavid 523002B00000G clearance 2.50 mm. Eight display sightlines, ZIF lever, keypad, connectors, barrel-plug clearance, reset access and M3 hardware/assembly checks pass. CAD only; physical print tolerance, fit, strength and airflow remain untested.
- Fresh heat model: board beneath U10 reaches 93.2 °C at 50 °C still-air assumption; U10 sheds 1.13 W and model reference is 85 °C. The full board model accounts for 2.83 W total dissipation; heatsink outer surface is modelled at about 93 °C. This remains a risk, not a measured temperature.
- Fresh PDN model: +5V at MAX7219 U6 peaks 3.2 Ω at 37.6 MHz against 1.64 Ω target (1.9x); modelled 152 mA step corresponds to 487 mV. Capacitor-to-load distances flagged: U1 9.39 mm, U8 8.39 mm, U9 10.8 mm, U7 8.39 mm, U13 28.4 mm, U3 13.0 mm, U5 9.94 mm. Simulation only; measure 5 V ripple at full display load.

## Sourcing findings
- Adapter: no newly qualified SKU. Requirement remains regulated 8 V DC preferred, 9 V fallback only after thermal/headroom review, >=1 A, centre-positive, exact 5.5 x 2.0 mm plug for CUI PJ-102A. Jex 8 V/1 A is regulated and centre-positive but uses 5.5 x 2.1 mm and is out of stock; reject. WarehouseSG 8.4 V/1 A listing is sold out, non-Safety-Mark/export-use-only and does not establish exact plug/polarity; reject. Do not use 12 V or force a 2.1/2.5 mm plug. Search references: https://www.jex-electronics.com/pa8v1a.html and https://warehousesg.com/products/power-adapter-8-4v1a-non-safety-mark.
- Keycaps: Krome Keycaps' own product page explicitly specifies individual 1U PBT caps, Cherry MX-style stem, Cherry profile option, custom UV-printed text/artwork, sold individually. Current displayed price £9.60 each; 20-cap arithmetic = £192 before shipping/tax. It is the strongest specification-matched supplier lead, but expensive; international shipping, taxes, colour, row profile selection and proof of all exact legends still need confirmation. Product: https://www.kromekeycaps.com/collections/cyo-individual-keycaps/products/create-your-own-custom-keycap. Cherry-profile alternative: https://www.kromekeycaps.com/collections/cyo-individual-keycaps/products/create-your-own-custom-cherry-keycap.
- Thockfactory NK20 remains unsuitable as listed: current product page explicitly says Mixed / Cherry 20 caps and its map includes 2U keys, not a fully 1U set: https://thockfactory.com/sg/products/custom-keycaps-yiancardesigns-nk20. Do not treat it as qualified for this keypad.
- Exact legend requirement remains 20 x 1U: 0–9, A–F, R, G, S, X; no Shift and no extra legends.
- U5 DIP-24 through-hole ZIF remains HOLD pending manufacturer-confirmed termination post diameter and finished-hole compatibility with existing 0.80 mm PCB drill. Do not buy previously rejected SMD/8.89 mm candidates or enlarge drills without owner approval.

## Purchasing and release consistency
- No BOM, order-list, inventory or workbook promotion was justified. The existing GitHub workbook binary synchronization remains open; previous four local six-sheet workbook copies were last verified identical at SHA-256 `e7a4d1005b9dc0f9d07d646c119feef69dcdc07af9b25a6a0f708ee1792599b3` (not rehashed in this run).
- 46/112 placements previously lacked factory JLCPCB/LCSC codes; placement/rotation preview remains required. No new fabrication export generated.
- No orders, payments, supplier contact, printing or irreversible external changes.

## Disposition
First-prototype engineering candidate only; not manufacturing-approved. Open risks: U10 thermal margin, +5V PDN, U5 socket mechanical fit, exact adapter, keycap landed price/legend proof, factory codes/placement review, workbook binary sync and physical first-article electrical/thermal/mechanical tests.

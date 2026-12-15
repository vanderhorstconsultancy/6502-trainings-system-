# Rev P engineering run — 16 Dec 2026, 03:16 SGT

## Reopened sources
- GitHub branch: main. Re-read `REV_P_STATUS.md` before work.
- Active PCBKit project: `pvooy7m2oxmlqdp6v`, Single Board Rev P.
- PCBKit project list also shows two older Rev P projects; they were not used.
- PCBKit shell and combined project check calls failed transiently (computer went away / internal error). No shell hash or local git-state verification is claimed.

## Fresh active-root checks
- Explicit schematic check of `board.kicad_sch`: no syntax problems; KiCad ERC reports zero violations.
- Explicit PCB check of `board.kicad_pcb`: no syntax problems; KiCad DRC reports no violations and nothing unconnected.
- PCBKit cross-file comparator still reports four PCB-only footprints H1–H4 at (6,194), (229,6), (6,6), (229,194) mm. These are mounting holes. Record electrical DRC clean, but full comparator not clean.
- Explicit enclosure check of `board.kicad_pcb`: ALL 36 checks pass. Board 240 x 200 x 1.6 mm; ASA base 245.7 x 205.7 x 14.1 mm; top 250 x 210 x 40 mm; both fit 256 mm envelope. Zero overlaps across 10 placed parts and 135 board solids. Minimum top-to-Aavid 523002B00000G clearance 2.50 mm. Displays, ZIF access, connectors, barrel access, keypad, reset and M3 hardware checks pass. CAD-only; printed fit, strength, tolerances, airflow and actual heatsink mounting remain untested.

## Fresh thermal and PDN analysis
- Heat model, 50 C still air: U10/ST L7805ABV dissipates 1.13 W; board beneath U10 reaches 93.2 C, exceeding the 85 C model reference. Modelled heatsink warmest surface about 93 C. Total board dissipation 2.83 W. This is a model, not a measured temperature.
- PDN: +5V at MAX7219 U6 peaks at 3.2 ohm at 37.6 MHz versus 1.64 ohm target (1.9x); a modelled 152 mA step corresponds to 487 mV. C29 resonates around 50 MHz with 4.6 nH loop. Nearest +5V decouplers: U1 9.39 mm, U8 8.39 mm, U9 10.8 mm, U7 8.39 mm, U13 28.4 mm, U3 13 mm, U5 9.94 mm. Keep thermal and PDN open; physical U10/heatsink/case temperature and full-display-load U6 ripple tests required.

## Sourcing screen
- Adapter requirement in the latest project status is regulated 8 V DC preferred, 9 V fallback only after thermal/headroom review, >=1 A, centre-positive, exact 5.5 mm OD / 2.0 mm ID for CUI PJ-102A. No candidate found this run that meets all requirements and has verified Singapore compliance.
- RS Singapore's current catalogue reviewed on 16 Dec 2026 shows common 2.1 x 5.5 mm products; examples include 10 V/1.25 A at S$19.09 ex GST and other incompatible voltages. Do not substitute these. Source: https://sg.rs-online.com/web/c/power-supplies-transformers/power-supplies/ac-dc-adapters/
- Singapore CPSO guidance identifies AC adaptors as controlled goods and specifies applicable safety standards; require the exact model's local registration/compliance evidence before sourcing approval. Source: https://www.consumerproductsafety.gov.sg/files/cps-info-booklet.pdf
- Ktechs Singapore's Mocha listing is S$35, ABS doubleshot, MX stem, but the product is a conventional full keyboard set and does not establish the exact twenty required 1U legends. Growerks advertises 2D-printed keycaps from S$1–2 each, but its page describes event/clicker products and does not establish a compatible MX-cross 1U base or the exact legend proof. Leads only, not approved. Sources: https://ktechs.store/products/mocha-keycaps and https://growerks.com.sg/custom-clickers-keycaps-singapore/
- Required legend set remains exactly 20 x 1U: 0–9, A–F, R, G, S, X; no Shift key and no extra legends.
- U5 remains unresolved. PCBKit parts search again returned ARIES 24-6554-11 as a nominal DIP-24 15.24 mm / 2.54 mm socket, but no primary evidence for post diameter and finished-hole compatibility with the active 0.80 mm drill. CONNFLY C72120 and XFCN C2874015 remain rejected because their actual mapped footprints are SMD/8.89 mm. CNC Tech 245-24-1-06 remains rejected; do not enlarge drill.

## Release control
- No schematic, PCB, BOM, CSV, workbook, inventory or order-list changes were made.
- GitHub binary workbook synchronization remains outstanding; the current local four-workbook hash in prior verified records is historical and was not rechecked this run.
- 46/112 factory placements lack JLCPCB/LCSC codes; placement/rotation review remains outstanding.
- No fabrication export, order, payment, supplier contact or print job.
- Disposition: first-prototype engineering candidate only; not manufacturing-approved.

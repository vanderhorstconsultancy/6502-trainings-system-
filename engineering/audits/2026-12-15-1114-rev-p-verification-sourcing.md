# Rev P verification and sourcing update — 15 December 2026, 11:14 SGT

## State reviewed
- Read `REV_P_STATUS.md` and the prior 10:16 audit from GitHub `main` before work.
- Active PCBKit project: `pvooy7m2oxmlqdp6v`, Single Board Rev P.
- Active source files are root `board.kicad_sch` and `board.kicad_pcb`; no source/design changes made.
- Fresh SHA-256: schematic `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`; PCB `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`; DESIGN.md `05bc7489af0200f5e7166a81bb84c07a06c2a78c028febd1c28be2583fe02217`.

## Fresh CAD checks
- Active root schematic: syntax clean; KiCad ERC reports zero violations.
- Active root PCB: KiCad DRC output reports zero violations and nothing unconnected. PCBKit's wrapper returns an error because its cross-file comparator finds exactly four extra PCB-only mechanical mounting footprints H1–H4 at (6,194), (229,6), (6,6), (229,194) mm. Record electrical DRC as clean, but full schematic/PCB parity as not clean; these holes are intentional and documented.
- Explicit active-board enclosure check: ALL 36 checks pass. Board 240 x 200 x 1.6 mm; ASA base 245.7 x 205.7 x 14.1 mm; top 250 x 210 x 40 mm; both fit 256 mm printer envelope. Zero overlaps against 135 board solids and between placed parts. Minimum roof-to-Aavid 523002B00000G gap 2.50 mm. ZIF access, eight display sightlines, keypad, connectors, barrel plug, reset switch, and M3 insert/screw assembly pass CAD. Physical print fit, strength, tolerances and airflow are untested.
- No new fabrication export generated: the known cross-file comparator differences remain, and previous export's 46/112 placements without factory codes still require resolution and placement/rotation review.

## Fresh thermal and PDN analysis
- Re-run on active root PCB, normal detail. At 50 °C still-air assumptions, U10/ST L7805ABV board-under-part reaches 93.2 °C (model reference 85 °C) at 1.13 W dissipation; modelled Aavid 523002B00000G outer surface peaks around 93 °C. The model notes junction temperature is higher than board temperature. This is not a measured temperature.
- +5 V impedance at U6/MAX7219 peaks at 3.2 Ω at 37.6 MHz against 1.64 Ω target (1.9×); a modelled 152 mA step corresponds to 487 mV. The model flags distant bypass capacitors: U1 9.39 mm, U8 8.39 mm, U9 10.8 mm, U7 8.39 mm, U13 28.4 mm, U3 13 mm, U5 9.94 mm. Keep thermal and PDN open pending first-article measurement; no copper/layout changes made.

## Sourcing review — 15 December
- Growerks current page advertises 2D artwork printed on a standard keycap from S$1–2 each and 2–4 weeks for branded 2D work. It separately describes custom-moulded caps as a 1,000-piece route. This is not proof that its standard blank is a Cherry-MX cross-stem 1U keyboard cap, nor does it confirm the requested 20 legends. Treat price as advertised starting indication only, not a quote or approved BOM price. Source: https://growerks.com.sg/custom-clickers-keycaps-singapore/
- Required keys remain exactly 20 single-legend 1U MX-cross caps: 0–9, A–F, R, G, S, X. No Shift, extra letters or secondary legends. No supplier has confirmed the complete specification; keycaps remain HOLD.
- ARIES 24-6554-11 is listed by DigiKey as a through-hole 24-position DIP ZIF, 15.24 mm row spacing, 2.54 mm post pitch, 2.78 mm post length, 1 A; listing shows 146 in stock and AUD 74.74 each before GST on the AU site, with a 10-week manufacturer lead time. Neither listing data retrieved nor available reseller data establishes the termination-post diameter/finished hole required for the active 0.80 mm drill. Remains an unqualified lead; do not buy or alter the footprint/drill. Source: https://www.digikey.com.au/en/products/detail/aries-electronics/24-6554-11/27590
- Adapter remains unresolved: exact requirement is regulated 8 V preferred, 9 V fallback only after thermal/headroom review, at least 1 A, centre-positive, 5.5 mm OD / 2.0 mm ID for CUI PJ-102A. This web search did not identify a verified exact SKU. Do not force 2.1/2.5 mm plugs or use 12 V. No adapter approved.

## Purchasing consistency and disposition
- Fresh PCBKit shell inventory: four current workbook copies (purchasing/, release/01_manufacturing/, release/04_order_pack/, release/05_purchasing/) are byte-identical SHA-256 `e7a4d1005b9dc0f9d07d646c119feef69dcdc07af9b25a6a0f708ee1792599b3`. The dated 7 Dec and 9 Dec workbook snapshots differ and remain historical, not current authority.
- GitHub binary workbook synchronization remains outstanding; this run did not change workbook, BOM, order CSVs, inventory checklist or quantities because no new sourcing evidence qualified a part.
- No orders, payments, print jobs, electrical design edits or irreversible actions.
- Disposition: first-prototype engineering candidate only, not approved for manufacture or ordering. Physical checks remain CPU/ACIA clocks, UART levels, keypad, displays, EEPROM timing/readback, U10/heatsink/case temperatures, +5 V ripple and enclosure fit/strength.

# Rev P verification and U5 sourcing review — 15 Dec 2026, 08:16 SGT

## Active project and source files
- PCBKit active project: `pvooy7m2oxmlqdp6v` — 6502 Hexadecimal Microcomputer Trainer, Single Board Rev P.
- Active root files inspected: `board.kicad_sch`, `board.kicad_pcb`, `DESIGN.md`.
- SHA-256 unchanged: schematic `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`; PCB `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`; DESIGN.md `05bc7489af0200f5e7166a81bb84c07a06c2a78c028febd1c28be2583fe02217`. No electrical design edits.

## Fresh CAD checks
- KiCad 10 schematic syntax: clean; ERC: zero violations.
- KiCad 10 PCB syntax: clean; DRC: zero violations; no unconnected pads.
- Cross-file schematic/PCB comparison still reports four PCB-only mechanical mounting footprints H1–H4 at (6,194), (229,6), (6,6), (229,194) mm. These are the intended mechanical holes, but the complete comparator is not clean. Do not describe full schematic/PCB parity as passed.
- Fresh enclosure check against active `board.kicad_pcb`: **ALL 36 CHECKS PASS**. Board 240 x 200 x 1.6 mm. ASA base 245.7 x 205.7 x 14.1 mm; top 250 x 210 x 40 mm; both fit 256 x 256 x 256 mm printer envelope. No overlaps among 10 placed enclosure parts and 135 board solids. Minimum top-to-Aavid 523002B00000G clearance 2.50 mm. Display sightlines DS1–DS8, EEPROM ZIF lever, connectors, 1U keypad clearance, barrel plug access, reset switch, four M3 inserts/screws and assembly sequence pass in CAD. Printed fit, tolerances, strength, airflow and actual thermal performance remain untested.

## Fresh thermal and power-integrity analysis
- Active-board heat analysis, 50 C still-air scenario: total modelled dissipation 2.83 W. U10/ST L7805ABV dissipates 1.13 W; PCB beneath U10 reaches 93.2 C versus 85 C model reference. Modelled Aavid heatsink warmest outer surface is about 93 C. The regulator junction is hotter than the board beneath it. This is a model, not a bench measurement.
- Active-board +5 V PDN: U6/MAX7219 peak 3.2 ohm at 37.6 MHz versus 1.64 ohm target (1.9x). A modelled 152 mA step corresponds to 487 mV. C29 resonates at about 50 MHz; multiple logic ICs have nearest +5 V bypass capacitors 8.39–28.4 mm away. These are model outputs, not measured ripple.
- Keep thermal and PDN OPEN. First article requires U10/heatsink/nearby PCB/case temperature logging and +5 V ripple measurement under full display load. Do not claim safe continuous operation from this model alone.

## U5 socket sourcing — ARIES 24-6554-11
- PCBKit library identifies ARIES Electronics 24-6554-11 as a through-hole DIP24 ZIF test socket, nominal 15.24 mm row spacing and 2.54 mm pitch; its mapped footprint is 26 through-hole pads (24 electrical plus mechanical), envelope 16.74 x 43.82 mm.
- DigiKey Japan listing identifies manufacturer part 24-6554-11 / A301AE-ND, 24-position closed-frame ZIF, through-hole, 15.24 mm row spacing, 2.54 mm post pitch, 2.78 mm termination-post length, 1 A rating, 10-week standard lead time; displayed price ¥8,461 each (¥9,307.10 including JCT). The JLCPCB extended listing shows zero stock and estimated US$34.1227.
- Crucial qualification gap: neither listing supplies a confirmed termination-post diameter or required finished PCB hole diameter. The 2.54 mm pitch and 2.78 mm post length do not establish fit in the active 0.80 mm drill. It is also a relatively large/expensive universal ZIF test socket, and body/lever clearance against the existing U5 location and enclosure has not been demonstrated.
- Therefore ARIES 24-6554-11 is a **research lead only, not approved**. Do not add it to the BOM, order it, change U5 footprint, or enlarge the 0.80 mm drill. Obtain the manufacturer mechanical drawing with post diameter and compare the exact footprint/body to the existing U5 pad pattern and enclosure before reconsideration.
- Supplier references: https://www.digikey.jp/en/products/detail/aries-electronics/24-6554-11/27590 ; https://jlcpcb.com/partdetail/Aries_Electronics_Inc-24_655411/C5883661

## Remaining purchasing/release blockers
- Adapter: retain the active design requirement of regulated 8 V DC preferred (9 V fallback only after thermal/headroom review), at least 1 A, centre-positive, exact 5.5 mm OD / 2.0 mm ID plug for CUI PJ-102A. No SKU currently verified against every condition; do not substitute 2.1/2.5 mm plugs or use 12 V.
- Keycaps: exactly twenty single-legend 1U MX-cross caps, legends `0–9, A–F, R, G, S, X`; no Shift, additional letters or secondary legends. Growerks S$1–2/key and keebs.sg custom set from S$120 remain indicative quote/sample leads only; stem, dimensions, exact legend map and delivered quotation are unconfirmed.
- Purchasing workbook: four PCBKit-local current workbook copies are byte-identical, but GitHub binary workbook discrepancy remains unresolved. Preserve the conservative local U5 rejection; do not overwrite the GitHub workbook without controlled cell-level reconciliation.
- Factory: 46/112 placements still lack JLCPCB/LCSC codes; factory placement/rotation preview remains outstanding. No new fabrication export was made because the full cross-file comparator remains non-clean.
- Release disposition: first-prototype engineering candidate only; not approved for manufacture or ordering. No orders, payments, print jobs or irreversible external changes in this run.

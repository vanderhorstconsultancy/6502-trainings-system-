# Rev P engineering audit — 16 Dec 2026, 09:17 SGT

## Source state
- GitHub `main` HEAD before this audit: `982340a37f322c6d13d98016497d953970414c15`.
- Active PCBKit project: `pvooy7m2oxmlqdp6v`, Single Board Rev P. Root active board selected explicitly: `board.kicad_pcb` (not an archived/alternate board).

## Fresh active-board checks
- PCBKit/KiCad check of `board.kicad_pcb`: syntax clean; KiCad DRC reports no violations and nothing unconnected.
- Schematic/PCB comparator still reports exactly four extra PCB-only footprints: H1–H4 at (6,194), (229,6), (6,6), (229,194) mm. These are the four mechanical mounting holes. Electrical DRC is clean; comparator is not clean.
- J1 net inspection: CUI PJ-102A, at (225,175) mm, rotated 180°. Pad 1 = VIN_RAW; pad 2 = GND; pad 3 unused. Existing PCB pad drills read 1.6 x 1.0 mm, 1.6 x 1.0 mm, and 1.0 x 1.6 mm. No connector or board edit was made.
- Fresh enclosure check against active root board: ALL 36 checks PASS. Board 240 x 200 x 1.6 mm; ASA base 245.7 x 205.7 x 14.1 mm and top 250 x 210 x 40 mm; both fit 256 mm printer envelope. Zero overlaps; minimum top-to-Aavid 523002B00000G clearance 2.50 mm. Connector/barrel plug access, keypad, displays, ZIF lever and M3 hardware checks pass. CAD result only; print tolerance, physical fit, strength and airflow remain untested.

## Power connector mating clarification
- The active design retains CUI PJ-102A. Manufacturer datasheet describes a Ø2.0 mm centre pin and Ø5.5 mm mating plug diameter; DigiKey's exact PJ-102A listing classifies it as 2.00 mm ID / 5.50 mm OD. The source material does not establish that every nominal 2.1 mm-ID plug will have a secure, in-tolerance fit. Therefore do not describe the 2.1 mm plug as guaranteed compatible solely because the outer diameter is 5.5 mm.
- This run leaves J1 and its existing three-hole PCB footprint unchanged. Before choosing an adapter lead, verify the actual plug's inner diameter and retention/continuity in the physical jack; do not force a plug. No adapter SKU was promoted to approved.
- Sources checked 16 Dec 2026: CUI PJ-102A datasheet https://prod-parts-data.s3.amazonaws.com/PJ-102A/datasheet/1_PJ-102A-CUI-Devices-datasheet-137942634.pdf ; DigiKey product listing https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/PJ-102A/275425.

## Purchasing / manufacturing status retained
- U5 remains HOLD: E-TEC LOP-624-S083-95 is the best dimensional candidate documented, but MOQ 18 / £90.90 ex VAT at Enrgtech and no confirmed one-piece Singapore source; no purchase or drill change.
- Keycaps remain unapproved pending proof of exactly 20 individual 1U legends `0–9, A–F, R, G, S, X`, MX-cross compatibility, and Singapore landed cost. No Shift or extra key.
- Adapter remains unapproved pending exact plug fit, regulated 8 V preferred / conditional 9 V fallback, at least 1 A, centre-positive and Singapore compliance.
- 46/112 factory placements still lack JLCPCB/LCSC codes; placement/rotation preview and refreshed manufacturing export remain open. GitHub binary workbook synchronization remains outstanding; no workbook or purchasing files changed.
- Thermal and +5 V PDN simulation risks remain open (U10/L7805ABV heat and U6/MAX7219 supply impedance); physical temperature and ripple measurements required.

## Disposition
No electrical design, schematic, PCB, enclosure, BOM, order-list, inventory, workbook or manufacturing-export changes were made. No orders, payments, supplier contact or print jobs. First-prototype engineering candidate only; not approved for manufacture or ordering.

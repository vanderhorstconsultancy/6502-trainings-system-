# Rev P engineering and sourcing audit — 16 Dec 2026, 05:15 SGT

## Scope and source review
- Re-read GitHub `main` (`REV_P_STATUS.md`, `README.md`, assembly checklist and KiCad source README) and reopened PCBKit project `pvooy7m2oxmlqdp6v`.
- Active PCBKit root files are `board.kicad_sch`, `board.kicad_pcb`, `DESIGN.md`; root SHA-256 values at inspection: schematic `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`, PCB `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`, DESIGN `05bc7489af0200f5e7166a81bb84c07a06c2a78c028febd1c28be2583fe02217`. PCBKit working directory reported no Git changes.
- The active board selection must be explicit: the project contains 148 board files. All PCB checks/analyses in this audit explicitly selected root `board.kicad_pcb`, not archived trials.

## Fresh verification
- Root schematic syntax clean; KiCad ERC reports zero violations.
- Root PCB syntax clean; KiCad DRC reports zero violations and zero unconnected pads. The PCBKit wrapper still returns an error because schematic/PCB pad comparison reports exactly four extra PCB-only mechanical mounting-hole footprints H1–H4 at (6,194), (229,6), (6,6), (229,194) mm. Record electrical DRC as clean, but full cross-file comparator as not clean.
- Enclosure check explicitly against root `board.kicad_pcb`: **36/36 checks pass**. Board 240 x 200 x 1.6 mm; ASA base 245.7 x 205.7 x 14.1 mm; top 250 x 210 x 40 mm; both fit 256 mm printer envelope. Zero overlaps among 10 placed case parts and 135 board solids. Minimum roof-to-Aavid 523002B00000G clearance 2.50 mm. Keypad, eight displays, ZIF lever, connectors, barrel plug, reset pin, M3 inserts and screws pass CAD checks. This is CAD only; physical print tolerance, strength, airflow and assembled fit remain untested.
- Fresh heat analysis at 50 C still-air: U10/ST L7805ABV dissipates 1.13 W; board under U10 93.2 C (model reference 85 C); modelled heatsink outer surface about 93 C. Fresh +5 V PDN peak at U6/MAX7219 is 3.2 ohm at 37.6 MHz versus 1.64 ohm target (1.9x); a modelled 152 mA step corresponds to 487 mV. Decoupling distance flags include U13 28.4 mm, U3 13.0 mm, U5 9.94 mm and U1 9.39 mm. These are model estimates, not bench measurements. Thermal and PDN remain open; do not infer safe full-load operation.

## U5 DIP-24 socket — new technically qualified lead, not yet orderable
- PCBKit library search results for CONNFLY DS1009-24AT1WX-0A2 (C72120, $0.073) and XKB X5621FV-2X12-C1524D7430 (C2684765, $0.738) are **rejected**: their actual mapped footprints are SMD, 8.89 mm row spacing, despite catalogue text claiming 15.24 mm THT.
- ZHOURI IC-24P (C5289490, $0.050) is likewise mapped to the same SMD/8.89 mm footprint; reject.
- New candidate: **E-TEC LOP-624-S083-95**. Manufacturer series datasheet explicitly identifies 24 pins, 15.24 mm row spacing, 2.54 mm pitch, and recommended PCB drill Ø0.8 mm. This matches the active U5 DIP-24 wide / 0.80 mm drill requirement at the key dimensions. Manufacturer datasheet: https://www.e-tec.com/v5/documents/pdfs/precision-ic-socket/IC_DIP%20sockets%20-%20LOP-SLP%20-%20low%20profile.pdf
- Singapore RS listing RS 615-4967 currently says unavailable / intended removal: https://sg.rs-online.com/web/p/dil-sockets/6154967
- Enrgtech lists pre-order, tube of 18, £5.05 each (18-piece quantity, £90.90 total ex VAT): https://www.enrgtech.co.uk/product/dil-sockets/ET14136318/LOP-624-S083-95
- Disposition: **mechanically qualified candidate, procurement HOLD** pending a practical one-piece source or owner acceptance of the 18-piece minimum and landed cost. No PCB drill change; no purchase.

## Adapter and keycaps
- Adapter requirement remains regulated 8 V DC preferred (9 V fallback only after loaded headroom/thermal review), >=1 A, centre-positive, exact 5.5 mm OD x 2.0 mm ID plug for CUI PJ-102A. No exact qualified SKU found. Reject 5.5 x 2.1/2.5 mm substitutes and 12 V. No adapter approved.
- Yuzu custom-keycap configurator lists $1.10 per 1U below 45U; 20-key arithmetic is $22 before shipping/tax. It supports custom legends and photo approval, but currency, exact MX stem/base compatibility and the complete twenty-key proof still need supplier confirmation: https://yuzukeycaps.com/custom-keycaps
- Growerks advertises 2D printed keycaps from S$1–2 each, but stem, profile and actual 20-piece quotation remain unconfirmed: https://growerks.com.sg/custom-clickers-keycaps-singapore/
- Required legends remain exactly 20 x 1U: 0–9, A–F, R, G, S, X. No Shift key or extra legends. No keycap order candidate approved.

## Document and release consistency
- GitHub assembly checklist specifies the current 8 V preferred / 9 V conditional fallback adapter and explicitly holds U5; it correctly rejects CNC Tech 245-24-1-06 because its drawing requires Ø1.00 mm holes.
- The live PCBKit `DESIGN.md` contains an older dated thermal-review paragraph still saying “Use a regulated 9 V DC adapter”. This conflicts with the current active design summary, current assembly checklist and README (8 V preferred). Treat the older sentence as stale historical text; the active input requirement remains 8 V preferred / conditional 9 V fallback. The compressed GitHub KiCad source archive is not synchronized to any live PCBKit text edit, so no such edit was made in this run.
- Four local workbook copies were not rehashed in this run; the last verified common hash is historical and should not be presented as a fresh check. GitHub workbook binary synchronization remains outstanding.
- Factory placement codes: 46/112 missing; placement/rotation preview remains required. No new fabrication export was generated.

## Actions and disposition
- No electrical/mechanical design edits, BOM/order-list/inventory/workbook changes, exports, purchases, supplier contact, payments or print jobs.
- Next useful steps: obtain E-TEC socket one-piece pricing/sample and inspect a physical sample against U5 footprint; resolve the stale 9 V historical wording in the source archive during a coordinated source refresh; qualify exact adapter and 20 keycaps; address U10 thermal and +5 V PDN with measured first-article tests.
- **Disposition: first-prototype engineering candidate only; not manufacturing-approved or production-ready.**

# Rev P scheduled engineering audit — 17 December 2026, 00:19 SGT

## Scope and source of truth
Reviewed PCBKit project `pvooy7m2oxmlqdp6v` (6502 Hexadecimal Microcomputer Trainer — Single Board Rev P), with the active root files `board.kicad_pcb`, `board.kicad_sch`, and `DESIGN.md`. Also reviewed GitHub `main` (head before this audit: `d23dc04bb6478e4f2c5734aa106ac5a2c657dec5`) and the purchasing README. The PCBKit working directory has no Git metadata; do not assume its files are byte-identical to GitHub files without an explicit comparison.

Active PCB SHA-256: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`.
Active schematic SHA-256: `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`.
Active `DESIGN.md` SHA-256: `05bc7489af0200f5e7166a81bb84c07a06c2a78c028febd1c28be2583fe02217`.

## Fresh native checks
- `board.kicad_pcb`: KiCad syntax clean; DRC reports no violations and nothing unconnected.
- Schematic/PCB comparison reports four extra footprints H1–H4 at the four board corners. These are the intentional mechanical mounting holes; retain as documented mechanical-only differences.
- `board.kicad_sch`: KiCad syntax clean; ERC reports no violations.
- Explicit enclosure check against `board.kicad_pcb`: **ALL 36 CHECKS PASS**. Base 245.7 × 205.7 × 14.1 mm; top 250.0 × 210.0 × 40.0 mm; both fit 256 mm printer envelope. Zero modelled overlaps; minimum heatsink clearance 2.50 mm; ZIF lever, eight display sightlines, connectors, barrel plug, keypad, and M3 hardware checks pass. This is CAD verification only; no physical print/fit/strength test.
- Fresh factory export: [board-fab.zip](https://pcbkit.io/api/downloads/de5acc46-e11f-4b22-8ef8-3a4504257543/board-fab.zip) (temporary one-week link). Two copper layers, 240 × 200 mm, closed outline, 10 Gerbers; 1,012 plated holes (including 3 slots), 64 NPTH; 112 placements (109 top, 3 bottom); 81 grouped BOM lines. **46/112 placements have no JLCPCB/LCSC part number.** Manual assembly/sourcing remains necessary; factory placement/rotation preview still required.

## Fresh heat and PDN analysis
- U10 L7805ABV: modelled board temperature **93.2 °C** at 50 °C still-air ambient, against the model's 85 °C board limit; estimated dissipation 1.13 W. The analysis explicitly says junction temperature is higher than the board under U10. Do not treat the prior 93.2 °C as a measured regulator temperature.
- +5 V at U6 MAX7219: **3.2 Ω at 37.6 MHz**, 1.9× the 1.64 Ω target; a modelled 152 mA step corresponds to 487 mV. C29's loop is 4.6 nH and resonates around 50 MHz. Nearest +5 V bypass distances also include U13 28.4 mm, U3 13 mm, U9 10.8 mm, U5 9.94 mm, U1 9.39 mm, and U7/U8 8.39 mm.
- These are model results with stated assumed loads, not oscilloscope or thermocouple measurements. No copper or component changes made. First-article test remains mandatory; if the model is borne out, create a reviewed power/decoupling revision rather than patching the current PCB without a full reroute and recheck.

## Procurement findings and holds
### Adapter
Active `DESIGN.md` specifies regulated **8 V DC, ≥1 A, centre-positive, 5.5 mm OD × 2.00 mm ID** plug for the unchanged CUI PJ-102A; 9 V is a fallback only after headroom/thermal review; 12 V is explicitly not the default. Current Singapore RS results predominantly show 5.5 × 2.1 mm plugs (e.g. RS PRO 12 V/1 A at S$19.09 ex GST) and are not compatible evidence for this jack. Amicus 12 V/1 A at S$12 has a 5.5 × 2.5 mm plug and is also rejected. No exact adapter SKU is qualified; leave the order row HOLD and J1 unchanged.
- Sources checked: https://sg.rs-online.com/web/c/power-supplies-transformers/power-supplies/ac-dc-adapters/ ; https://amicus.com.sg/products/wall-adapter-power-supply-12vdc-1a/

### Keycaps
Krome's direct custom Cherry text keycap page currently states **£3.00 each**, 1U PBT, Cherry MX-style stem, UV-printed text, selectable R1–R4 row height; 20 at the displayed direct price = **£60 before shipping/tax/import**, with mock-up 1–3 working days and production 5–7 working days after approval. Its collection page currently lists the same Cherry text product at **£3.60**, so price discrepancy remains; do not turn £60 into a confirmed landed price. The distinct OEM text product is £3.60 in the collection; the £9.60 OEM image/design-builder is not the same product.
- Direct listing: https://www.kromekeycaps.com/products/create-your-own-custom-cherry-text-keycap
- Collection listing: https://www.kromekeycaps.com/collections/cyo-individual-keycaps
- The board has 20 1U MX footprints arranged in five physical rows of four (19.05 mm pitch). Krome offers only four sculpted row variants R1–R4. A uniform R3 set across all 20 is the simplest non-sculpted-by-board-row option to request as a proof, but this is a recommendation, not a user-approved final profile. Require supplier proof of the exact legends in the 4-column × 5-row order: `0 1 2 3 / 4 5 6 7 / 8 9 A B / C D E F / R G S X`. Custom text products are non-returnable; no order.
- The older Ktechs 143-key set remains only a candidate because its listing does not confirm all 20 required 1U legends. Do not silently replace it in the BOM.

### U5 socket
Keep the existing 0.80 mm PCB drill. E-TEC LOP-624-S083-95 remains a candidate (DIP-24, 2.54 mm pitch, 15.24 mm row spacing); supplier listing is not a confirmed Singapore landed quote and shows a large minimum quantity/pre-order. The exact manufacturer tail recommendation must be checked against the actual footprint drill/tolerance before purchase. Do not use the rejected CNC Tech 245-24-1-06 and do not enlarge the board holes.

## Purchasing/workbook consistency
PCBKit has four current workbook copies with identical SHA-256 `e7a4d1005b9dc0f9d07d646c119feef69dcdc07af9b25a6a0f708ee1792599b3` in `purchasing/`, `release/01_manufacturing/`, `release/04_order_pack/`, and `release/05_purchasing/`. The dated `release/05_purchasing/6502_RevP_Order_and_Inventory_2026-12-07.xlsx` is older (SHA-256 `d9d9b02c693c32cb6d3169bc46d89b5da34103858741c5b54eee6bd9557ebe32`). This run did not rewrite workbook or CSVs: supplier selection, landed pricing, and final keycap proof are not settled, and historical order-pack contents need controlled reconciliation.

The GitHub purchasing README is broadly consistent on the 8 V adapter target, but still describes Ktechs as the only keycap candidate and contains a dated 9 Dec export summary. Update the procurement record only after a Krome proof/quote and a sourcing decision. Do not infer that PCBKit working files and repository files are synchronized.

## Release disposition
**Controlled first-prototype candidate only; not order-ready for turnkey assembly and not approved for manufacture.** Bare-board export exists, but 46 placement codes are missing and factory preview is outstanding. U10 thermal and +5 V PDN simulations are unresolved; physical thermal, ripple, clock/UART/EEPROM functional, and enclosure print/fit/strength tests remain open. No orders, payments, or external irreversible actions were made. No electrical design or purchasing workbook files were modified in this run.

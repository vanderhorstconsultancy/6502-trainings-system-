# Rev P scheduled verification — 19 December 2026, 07:12 SGT

## Starting state
- GitHub `main` before this record: `b262674d540cc1bda49cd468f13ce284863f0550`.
- Active PCBKit project: `pvooy7m2oxmlqdp6v`, Single Board Rev P.
- Active root source SHA-256:
  - `board.kicad_sch`: `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`
  - `board.kicad_pcb`: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`
- PCBKit project filesystem was inspected before checks; active BOM, order CSVs, inventory checklist, workbook and manufacturing release files are present. No uncommitted Git status was reported by the project sandbox (the project is not the GitHub repository checkout).

## Fresh checks on the active root files
- `board.kicad_sch`: syntax clean; KiCad ERC reports no violations.
- `board.kicad_pcb`: syntax clean; KiCad DRC reports no violations and nothing unconnected. The wrapper's cross-file comparison reports only four extra PCB footprints: H1–H4 at the board corners, the intentional mechanical mounting holes. The wrapper returned a non-zero tool envelope for those expected parity differences; its embedded DRC result itself is clean.
- Active-board enclosure check: **36/36 checks pass**. Board 240.0 × 200.0 × 1.6 mm; base 245.7 × 205.7 × 14.1 mm; top 250.0 × 210.0 × 40.0 mm. Both printed parts fit a 256 mm printer envelope. Largest modelled overlap 0.0000 mm³; minimum roof-to-Aavid 523002B00000G heatsink clearance 2.50 mm. ZIF access, all eight display sightlines, J3/J4/JP1 access, 1U keycap clearance, barrel-plug access and M3 hardware pass. CAD-only; printed fit, strength, airflow and thermal behaviour are not established.
- Fresh normal-detail heat/PDN analysis:
  - U10 L7805 board-under-part temperature: 93.2 °C in the 50 °C still-air scenario, versus the model's 85 °C reference threshold; modelled U10 dissipation 1.13 W. This is a model, not a measured temperature.
  - +5 V at MAX7219 U6: 3.2 Ω peak at 37.6 MHz against 1.64 Ω target; modelled 152 mA step is 487 mV. PDN analysis also flags remote decoupling at U1, U3, U5, U7, U8, U9 and U13. These are model outputs, not measured rail ripple.
- Fresh factory export generated from explicit `board.kicad_pcb`: [board-fab.zip](https://pcbkit.io/api/downloads/1b2f1781-f0f4-4506-8e58-114c687bb1d2/board-fab.zip) (temporary link, approximately one week). Export reports 2 copper layers, 240 × 200 mm closed outline, 10 Gerbers, 1,012 plated holes (3 slots included), 64 NPTH, 112 placements (109 top / 3 bottom), 81 BOM lines. 46/112 parts have no JLCPCB/LCSC number, so this is bare-board/manual sourcing, not turnkey assembly. Factory rendered component/rotation/polarity preview remains to be inspected.

## Current public sourcing recheck
- U5 remains E-TEC LOP-624-S083-95. Manufacturer/catalogue evidence supports the 0.80 mm drill, but no new confirmed Singapore landed quotation or deliverable stock was found. RS listings still show the 24-way item unavailable/discontinued in surfaced regions. A Hong Kong RS listing for other E-TEC socket sizes is not evidence of stock for this exact 24-way SKU. Keep U5 on purchasing HOLD; do not alter the 0.80 mm holes. Sources: https://www.e-tec.asia/fileadmin/user_upload/CatalogDownload/PDF/IC-10.pdf ; https://sg.rs-online.com/web/p/dil-sockets/6154967 ; https://hken.rs-online.com/web/b/e-tec/
- Adapter: no verified Singapore-stocked regulated 8 V DC, at least 1 A, centre-positive supply with exact 5.5 mm OD × 2.0 mm ID plug was found in this search. Keep HOLD; reject 5.5 × 2.1 mm and 5.5 × 2.5 mm substitutes. Use current-limited bench supply for initial bring-up.
- Yuzu custom keycaps: current published price is US$1.10 per 1U for sets below 45u; 20 × 1U = US$22. Published shipping is US$15 to most destinations, making US$37 an indicative total before exact Singapore checkout charges/import fees. Production up to 9 working days; custom artwork receives photo approval before shipping. Confirm MX-cross stem, selected profile, and all 20 required legends (`0–9, A–F, R, G, S, X`) in the proof. No proof has been prepared or approved. Sources: https://yuzukeycaps.com/custom-keycaps ; https://yuzukeycaps.com/guides/orders/shipping ; https://yuzukeycaps.com/faq

## Purchasing/release consistency
- No source met the approval threshold for changing U5 or adapter status, so BOM quantities, supplier order CSVs and inventory ownership were not changed.
- No workbook values changed; existing purchasing workbook and duplicate release copies remain untouched.
- No schematic/PCB geometry or enclosure source was modified. No orders, payments or irreversible external actions.
- First-article physical tests remain required: regulator/heatsink/case temperatures, U6 +5 V ripple at full display load, CPU/ACIA clocks, UART levels, keypad, MAX7219 and EEPROM timing/full-image readback.

**Disposition: first-prototype candidate only; not production-approved and not turnkey-assembly-ready.**

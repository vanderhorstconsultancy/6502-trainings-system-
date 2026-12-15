# Rev P fresh verification and sourcing audit — 15 December 2026, 10:16 SGT

## Source state inspected
- GitHub `main` status was read before work; latest observed commit: `0ee4d95931148c226a23621238bcad8afcbc7e40`.
- Active PCBKit project: `pvooy7m2oxmlqdp6v`, Single Board Rev P. Explicitly used root `board.kicad_sch` and `board.kicad_pcb`, not archived/alternate boards.
- Active source hashes unchanged: schematic `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`; PCB `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`; `DESIGN.md` `05bc7489af0200f5e7166a81bb84c07a06c2a78c028febd1c28be2583fe02217`. No design-source edits.

## Fresh CAD checks
- Schematic syntax clean; KiCad ERC reports zero violations.
- PCB syntax clean; KiCad DRC reports zero violations and nothing unconnected.
- PCBKit's cross-file comparator still reports exactly four extra PCB-only mounting-hole footprints H1–H4 at (6,194), (229,6), (6,6), (229,194) mm. These are intentional mechanical features documented in DESIGN.md. Thus electrical DRC is clean; the full comparator is not clean. No export generated.
- Explicit active-root enclosure check: **all 36 checks pass**. Board 240 x 200 x 1.6 mm; ASA base 245.7 x 205.7 x 14.1 mm; top 250 x 210 x 40 mm; both fit 256 mm printer envelope. No overlaps; minimum top-to-Aavid 523002B00000G gap 2.50 mm. ZIF access, eight display sightlines, keypad, connectors/barrel plug and M3 inserts/screws pass CAD. Physical print, strength, fit tolerances and airflow remain untested.

## Fresh heat and PDN models
- At 50 °C still-air assumptions, U10/ST L7805ABV dissipates 1.13 W; board beneath U10 reaches 93.2 °C against the model's 85 °C reference. The heatsink outer surface is modelled near 93 °C. This is a model, not a measured junction/case temperature. First-article thermal logging remains mandatory.
- +5 V impedance at U6/MAX7219 peaks at 3.2 Ω at 37.6 MHz versus 1.64 Ω target (1.9x); modelled 152 mA load step corresponds to 487 mV. C29's modelled resonance is 50 MHz; several IC bypass capacitors are 8.39–28.4 mm from their loads.
- DESIGN.md records the 2.50 mm heatsink clearance and modelled 5 V PDN concern as accepted for first-article evaluation. This does not close the thermal or PDN validation: measure U10/heatsink/PCB/case temperatures and U6 ripple at full display load before extended operation or production use.

## Sourcing review — 15 December 2026
- **Keycaps:** Growerks' current Singapore page advertises 2D artwork printing on standard keycaps from S$1–2 each, and says branded 2D jobs typically take 2–4 weeks. It also describes 1U as 19.05 mm. It does not confirm MX-cross stem dimensions, that the base caps are suitable keyboard 1U caps, surface durability/legibility, or the complete required legend map. Treat as a quotation/sample lead only, not a qualified SKU or approved price. Required set remains exactly 20 single-legend 1U MX-stem keys: 0–9, A–F, R, G, S, X; no Shift, extra letters or secondary legends. Source: https://growerks.com.sg/custom-clickers-keycaps-singapore/
- **Adapter:** current RS Singapore and element14 catalogue results show nearby 5 V/12 V/24 V supplies and mostly 5.5 x 2.1 mm connectors, but no verified regulated 8 V, >=1 A, centre-positive supply with exact 5.5 mm OD / 2.0 mm ID plug for CUI PJ-102A. No candidate is approved; do not force a 2.1/2.5 mm plug. Requirement remains regulated 8 V preferred, 9 V fallback only after thermal/headroom review, at least 1 A, centre-positive. Sources: https://sg.rs-online.com/web/c/power-supplies-transformers/power-supplies/ac-dc-adapters/ and https://sg.element14.com/c/power-supplies/ac-dc-converters/ac-dc-external-plug-in-adaptor-power-supplies
- **U5 socket:** ARIES 24-6554-11 is confirmed by DigiKey listing as a through-hole DIP-24 ZIF, 15.24 mm row spacing, 2.54 mm post pitch, 2.78 mm post length, 1 A, current listing 129 in stock and ¥8,461 each. However, neither that listing nor the retrieved evidence confirms termination-post diameter/required finished hole against the active 0.80 mm drill. Manufacturer lead time shown as 10 weeks. JLCPCB lists the same MPN at US$34.12 but zero stock. It remains a lead, not a qualified replacement; do not buy or change the footprint/drill. Sources: https://www.digikey.jp/en/products/detail/aries-electronics/24-6554-11/27590 and https://jlcpcb.com/partdetail/Aries_Electronics_Inc-24_655411/C5883661

## Purchasing / release disposition
- No evidence justifies changing BOM supplier/price/status, order lists or inventory quantities. No workbook or binary synchronization performed; the previously documented GitHub-vs-PCBKit workbook discrepancy remains open.
- 46/112 factory placements still lack JLCPCB/LCSC codes; placement/rotation preview remains required. No new fabrication export generated because full schematic/PCB comparator still reports H1–H4.
- No schematic, PCB, enclosure source, BOM, CSV, workbook or order list modified. No orders, payments, print jobs or irreversible actions.
- Disposition: first-prototype engineering candidate only, not manufacturing-approved. Bench validation remains CPU/ACIA clocks, UART levels, keypad, MAX7219, EEPROM timing/readback, U10 thermal behaviour, +5 V ripple and enclosure fit/strength.

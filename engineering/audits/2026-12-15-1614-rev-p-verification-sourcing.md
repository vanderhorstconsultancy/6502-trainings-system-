# Rev P engineering and sourcing audit — 15 December 2026, 16:14 SGT

## Baseline and active project
- Re-read GitHub `main`; latest observed commit before this audit: `039973271130626c5981c41273b893967fd41196`.
- PCBKit project: `pvooy7m2oxmlqdp6v`, Single Board Rev P. Explicitly used the active root files `board.kicad_sch` and `board.kicad_pcb`, not archived/alternate boards.
- Active schematic SHA-256: `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`.
- Active PCB SHA-256: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`.
- No schematic or PCB edits in this run.

## Fresh verification
- Schematic syntax: clean; KiCad ERC: zero violations.
- PCB syntax: clean; KiCad DRC: zero violations; no unconnected pads.
- Cross-file comparator reports exactly four PCB-only footprints: mounting holes H1–H4 at (6,194), (229,6), (6,6), and (229,194) mm. These are mechanical mounting features; electrical DRC is clean, but the complete comparator is not clean.
- Explicit enclosure check against `board.kicad_pcb`: **36/36 checks pass**. Board 240 x 200 x 1.6 mm; ASA base 245.7 x 205.7 x 14.1 mm; top 250 x 210 x 40 mm. Both fit a 256 x 256 x 256 mm printer envelope. No overlaps across 10 placed parts and 135 board solids. Minimum top-to-Aavid 523002B00000G clearance is 2.50 mm. Display sightlines, 1U keycap envelope, EEPROM ZIF lever, connectors, barrel plug access, reset switch, M3 inserts/screws and assembly sequence pass CAD checks. This does not prove printed fit, strength, tolerances, airflow or thermal performance.

## Thermal and PDN model — unresolved
- At 50 C still-air scenario, U10/ST L7805ABV dissipates 1.13 W; board beneath U10 is modelled at 93.2 C versus the model's 85 C reference. Modelled heatsink outer surface is about 93 C.
- +5V at U6/MAX7219 peaks at 3.2 ohm at 37.6 MHz versus 1.64 ohm target (1.9x). A modelled 152 mA step corresponds to 487 mV. The model identifies distant local bypass capacitors on several ICs.
- These are model results, not measurements. Keep thermal and PDN OPEN. First-article validation must measure regulator/heatsink/case temperatures and +5V ripple at full display load. Do not treat CAD clearance as thermal sign-off.

## Sourcing findings
### U5 DIP-24 socket
- ARIES 24-6554-11 is a genuine through-hole 24-position ZIF candidate, with 15.24 mm row spacing, 2.54 mm post pitch, 2.78 mm post length, 1 A rating and 10-week manufacturer lead time shown by DigiKey.
- DigiKey Japan currently displays ¥8,461 for one. This is a regional listing price, not a Singapore landed quote.
- The supplier listing does not disclose the termination-post diameter/required finished hole in the visible attributes. Compatibility with the active 0.80 mm drill, body envelope and existing U5 footprint is therefore NOT established. Keep HOLD; do not buy, alter the drill, or promote it to the BOM.
- Reference: https://www.digikey.jp/en/products/detail/aries-electronics/24-6554-11/27590

### Keycaps
- Required set remains exactly twenty single-legend 1U caps: `0–9, A–F, R, G, S, X`; no Shift key, extra letters or secondary legends.
- Growerks advertises 2D printing on standard keycaps from S$1–2 each and describes 1U as 19.05 mm. It does not establish that its base caps have a Cherry-MX cross stem, nor confirm the exact 20-key map. S$20–40 is only arithmetic from the advertised starting range, not a quote.
- keebs.sg explicitly advertises custom-designed and printed keycap sets starting at S$120. This is a more directly relevant custom-keyboard route than an event clicker-only offer, but the page gives no confirmed 20-key minimum/price, stem, profile, legends, material or sample terms.
- Neither supplier is qualified. Obtain a physical sample and written confirmation of MX cross stem, 1U dimensions, single legends and the exact 20-key map before approval.
- References: https://growerks.com.sg/custom-clickers-keycaps-singapore/ ; https://keebs.sg/pages/about

### Power adapter
- Active design requirement remains regulated 8 V DC preferred; 9 V fallback only after thermal/headroom review; at least 1 A; centre-positive; exact 5.5 mm OD / 2.0 mm ID plug for CUI PJ-102A.
- Fresh Singapore search again found near-matches only: Unicell PS090100PC04 at S$10.17 is 9 V/1 A, centre-positive, but 5.5 x 2.5 mm; Robot R Us at S$9.80 is 9 V/1 A, centre-positive, but 5.5 x 2.1 mm. Neither fits the specified 2.0 mm centre pin. No exact 8 V / 9 V fallback SKU was qualified.
- Do not force 2.1/2.5 mm plugs, use 12 V, or change J1 without owner approval.
- References: https://www.battery.com.sg/product/it/led/led-product/9v-1a-singapore-safety-mark-adapter ; https://robot-r-us.com.sg/p/9v-1a-ac-dc-power-adapter-with-barrel-connector

## Purchasing and release state
- No new evidence justifies changing the approved BOM, adapter order list, socket order list, inventory quantities or workbook. No workbook binary sync was attempted in this run.
- Existing open manufacturing tasks remain: 46 of 112 placement rows lack JLCPCB/LCSC codes; placement/rotation preview still needs review; full comparator has four intentional mounting-hole differences.
- No fabrication export, supplier contact, purchase, payment, print job or irreversible action was performed.
- Disposition: first-prototype engineering candidate only; not approved for manufacture or ordering. Physical first-article tests remain mandatory.

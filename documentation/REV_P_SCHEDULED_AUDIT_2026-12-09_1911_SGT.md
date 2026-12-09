# Rev P scheduled verification — 9 December 2026, 19:11 SGT

## Files reviewed
- GitHub `main` latest before this audit: `3b467fa206c5a9183939986bd73ab5de34a19730`.
- PCBKit project: `pvooy7m2oxmlqdp6v`, active root files `board.kicad_pcb` and `board.kicad_sch`.
- Active PCB SHA-256: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`.
- Active schematic SHA-256: `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`.
- No schematic, PCB, firmware or purchasing source files were edited in this run.

## Fresh verification
- PCBKit check of explicit `board.kicad_pcb`: syntax clean; DRC reports no violations and nothing unconnected. Schematic/PCB compare reports four extra PCB footprints H1–H4 at (6,194), (229,6), (6,6), (229,194) mm. These are the four intentional mounting holes; comparison is not literally zero-difference.
- PCBKit check of explicit `board.kicad_sch`: syntax clean; ERC reports no violations.
- Enclosure check against explicit active board: **36/36 checks pass**. Base 245.7 × 205.7 × 14.1 mm; top 250.0 × 210.0 × 40.0 mm; both fit 256 × 256 × 256 mm. 135 board solids have known heights; no overlaps; minimum top-to-Aavid 523002B00000G clearance 2.50 mm; ZIF, eight display sight lines, keypad, connector access, M3 inserts and M3×8 screws pass. CAD fit is not structural/drop certification.
- Fresh PCBKit heat/PDN analysis: at 50 °C still-air assumptions U10 L7805 board temperature is 93.2 °C against 85 °C model limit, with 1.13 W estimated dissipation. +5 V peak impedance at U6 is 3.2 Ω at 37.6 MHz against 1.64 Ω target; 152 mA step model predicts 487 mV movement. These are model outputs, not measurements. User has accepted evaluating the PDN concern on the first prototype; full-load ripple and regulator/heatsink temperature measurement remain mandatory. Thermal margin remains a serious prototype risk.
- Fresh fabrication export generated from the active board: [board-fab.zip](https://pcbkit.io/api/downloads/070418eb-18a8-4c83-9c81-22ee01540f36/board-fab.zip) (temporary PCBKit download, approximately one week). Export: two copper layers, 240 × 200 mm, closed outline, 10 Gerbers; 1,012 plated holes including 3 slots, 64 NPTH; 112 placements (109 top, 3 bottom), 81 BOM lines. **46/112 parts have no JLCPCB/LCSC code**, so this is bare-board plus manual sourcing, not turnkey assembly. Inspect the factory placement/rotation preview before fabrication.

## Purchasing audit
- Existing 9 Dec price evidence is explicitly a partial 7 Dec snapshot: CHERRY MX2A-11NW switches SGD 2.40 each ex GST (20 = SGD 48 ex GST); Kingbright SC56-11EWA displays SGD 3.62 each ex GST (8 = SGD 28.96 ex GST); Aavid 4880G mounting kit SGD 1.78; 523002B00000G heatsink USD 3.49. The three SGD rows total SGD 78.74 before GST/shipping; heatsink separately USD. Not a complete BOM total; recheck stock and quotes.
- Ktechs still lists White on Black with Sublegends and Black on White with Sublegends at SGD 35. A current Ktechs product catalogue also lists Cherry profile options. No seller-published key-by-key inventory proves all twenty 1U legends `0–9, A–F, R, G, S, X`; do not approve either set without confirmation. Seller contact: hello@ktechs.store; showroom 37 Lor 23 Geylang, #07-05, Singapore 388371.
- No verified regulated 8 V DC, ≥1 A, centre-positive supply with exact 5.5 × 2.0 mm plug was found. Do not substitute 5.5 × 2.1 or 2.5 mm. A 9 V fallback needs loaded headroom and thermal review.
- Distinguish missing manufacturer part numbers from missing JLCPCB/LCSC assembly codes: the active export specifically reports 46 missing assembly codes; this does not mean 46 BOM references have no MPN.
- The PCBKit workspace purchasing workbook and older local manufacturing archive have not been reconciled to this fresh export. Do not replace the GitHub workbook or BOM with the older 7 Dec local copies. Rebuild those deliverables only from a controlled active-board export and then verify row counts and checksums.

## Disposition
First-prototype candidate only; not production-approved. Holds: factory preview inspection, adapter exact SKU, 20-key 1U cap coverage, full BOM price/stock refresh, and physical thermal/electrical bring-up. No purchases, paid services, or external orders were submitted.

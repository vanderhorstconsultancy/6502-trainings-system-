# Rev P follow-up audit — 16 Dec 2026, 10:18 SGT

## Source state checked
- GitHub `main` HEAD before this audit: `d1607938dc585131ee5e65897e02ee792f24c142` (09:17 J1 mating/enclosure audit).
- Active PCBKit project: `pvooy7m2oxmlqdp6v`, Single Board Rev P.
- Active PCBKit root source files inspected: `board.kicad_pcb` SHA-256 `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`; `board.kicad_sch` SHA-256 `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`. These are the known active-root hashes; the PCBKit project workspace is not a Git clone, so GitHub and PCBKit were checked separately.
- J1 net inspection on the explicitly selected root board: CUI PJ-102A at (225,175), rotated 180°; pad 1 VIN_RAW, pad 2 GND, pad 3 unused.

## Important power-plug correction
- Manufacturer PJ-102A documentation specifies a 2.0 mm centre pin and a 5.5 mm mating plug outer diameter. DigiKey's exact PJ-102A product listing classifies it as a 2.00 mm ID / 5.50 mm OD jack.
- Therefore a generic plug advertised as 5.5 x 2.1 mm is NOT confirmed compatible. Do not assume 2.1 mm ID will provide proper contact/retention, and do not force it into J1. Source a 5.5 x 2.0 mm ID plug, or physically verify a specific lead with insertion/retention and continuity before use.
- This clarifies the previous conversational suggestion that the existing jack could simply accept a 2.1 mm plug: that was too confident. No connector or footprint change is needed to retain the existing jack; the adapter lead must match it.
- Datasheet: https://prod-parts-data.s3.amazonaws.com/PJ-102A/datasheet/1_PJ-102A-CUI-Devices-datasheet-137942634.pdf
- DigiKey exact part listing: https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/PJ-102A/275425

## Fresh verification attempted
- PCBKit `nets` on explicit root board returned the J1 pad/net assignments above.
- PCBKit `check` for explicit root `board.kicad_pcb` failed internally in this run; no new DRC/ ERC result is claimed.
- PCBKit enclosure check against explicit root `board.kicad_pcb` started a build but had not completed when this audit was written. The previously committed 09:17 audit reports 36/36 CAD checks passed; this run does not claim a new completed enclosure result.
- Existing local report files are dated 11 Dec (DRC) and 14 Dec (ERC); they are not represented as fresh checks from this run.

## Sourcing and release state
- Krome's current custom OEM 1U PBT keycap builder lists £9.60 per individual keycap, tax included, shipping extra. At that listing price, 20 separate caps would be £192 before shipping. It confirms 1U OEM PBT and Cherry MX-style fit, but the exact 20-legends proof and a production quote remain unapproved. Listing: https://www.kromekeycaps.com/collections/cyo-individual-keycaps/products/create-your-own-custom-keycap
- Singapore AC adapters in controlled categories require the applicable SAFETY Mark registration. Verify the exact model and registration; a generic marketplace listing is not sufficient. CPSC Singapore guidance: https://www.consumerproductsafety.gov.sg/consumers/choose-safer-products/look-for-the-safety-mark/
- U5 DIP-24 socket remains unresolved; preserve the existing 0.80 mm PCB drill until an exact manufacturer's drawing proves fit.
- Existing open risks remain: U10/L7805ABV thermal model, U6/MAX7219 5 V PDN/ripple, 46/112 missing factory placement codes, physical enclosure fit/strength/airflow, exact adapter lead, exact keycap proof, and GitHub binary workbook synchronization.

## Disposition
No schematic, PCB, BOM, order list, inventory, workbook, adapter, keycap order, or enclosure design was changed. No order, payment, supplier contact, or print job was made. Engineering candidate only; not approved for manufacture or ordering.

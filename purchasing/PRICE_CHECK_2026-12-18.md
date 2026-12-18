# Rev P sourcing check — 18 December 2026

This is a dated public-listing review, not a supplier quote or purchase approval.

## U5 — 24-pin ACIA socket

- E-TEC's manufacturer catalogue identifies LOP-624-S083-95 as a 24-contact dual-in-line socket with 15.24 mm row spacing, 2.54 mm pitch and terminal style 083. It specifies a recommended PCB drill diameter of 0.8 mm. This is a manufacturer-documented dimensional match for active U5's existing 0.80 mm drill. The terminal drawing identifies a 0.75 mm solder tail.
- Manufacturer catalogue: https://www.e-tec.asia/fileadmin/user_upload/CatalogDownload/PDF/IC-10.pdf (LOP/SLP series, catalogue page 17).
- RS Singapore lists RS 615-4967 / LOP-624-S083-95 but currently marks it unavailable and says it may be removed from range: https://sg.rs-online.com/web/p/dil-sockets/6154967.
- RS Taiwan lists a tube of 18 at TWD 2,206.80 ex tax (TWD 122.60 each) and in stock, but this is not Singapore stock or a landed Singapore quote: https://twen.rs-online.com/web/b/e-tec/?pn=3.
- Enrgtech lists pre-order supply and inconsistent stock messaging; it is not a Singapore landed quote: https://us.enrgtechglobal.com/product/dil-sockets/ET14136318/lop-624-s083-95.
- **Disposition:** geometry qualified on manufacturer documentation; commercial source still HOLD. Keep the PCB's 0.80 mm drill unchanged. Do not add to the approved buy list until a supplier confirms deliverable quantity, lead time and Singapore landed price.

## Custom keycaps

- Yuzu's current custom page lists US$1.10 per 1U below 45 units. Twenty 1U caps therefore have a US$22 base price. Its shipping guide advertises US$15 to most destinations, giving an indicative US$37 before Singapore-specific checkout adjustments or local charges.
- Custom page: https://yuzukeycaps.com/custom-keycaps. Shipping: https://yuzukeycaps.com/guides/orders/shipping.
- Production is stated as up to 9 working days; custom caps receive a photo proof for approval before dispatch. Singapore delivery averages are described as usually under a week after dispatch; the general range is 4–18 days after dispatch.
- **Disposition:** price lead only. Obtain written confirmation of the MX-cross stem, exact profile/1U dimensions, complete 20-key legend proof (`0–9, A–F, R, G, S, X`) and final Singapore checkout total. No purchase line approved.

## Power adapter

- Required: regulated 8 V DC preferred, at least 1 A, centre-positive, exact 5.5 mm OD × 2.0 mm ID plug for CUI PJ-102A. Do not use 12 V.
- Fresh search surfaced an 8 V / 1 A centre-positive Ampul supply with a 5.5 × 2.1 mm plug, priced at €5.85 and shown in stock: https://ampul.eu/en/adapter-power-supply/3857-power-supply-socket-8v-1a-55x21mm. It is explicitly the wrong plug size and is rejected.
- **Disposition:** adapter remains HOLD. Use the current-limited bench supply for first bring-up.

## Scope and release

No schematic, PCB, footprint, BOM quantity, inventory ownership, supplier order CSV or workbook changed. The U5 drawing resolves the dimensional question, not procurement availability. Keycap and adapter remain unapproved. Thermal and +5 V PDN concerns still require first-article measurements. First-prototype candidate only, not production-approved or turnkey-assembly-ready.

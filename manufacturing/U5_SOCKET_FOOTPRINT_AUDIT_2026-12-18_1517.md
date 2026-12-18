# U5 socket sourcing and footprint audit — 18 December 2026, 15:17 SGT

## Active design facts
- Active PCBKit project: `pvooy7m2oxmlqdp6v`.
- Active root source hashes: PCB `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`; schematic `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`.
- U5 is MC68B50CP ACIA, footprint `Package_DIP:DIP-24_W15.24mm_Socket`, 15.24 mm row spacing, 2.54 mm pitch, 0.80 mm plated drill.
- Active root schematic ERC: no violations. Active root PCB DRC: no violations and nothing unconnected. The parity checker reports only H1–H4 as intentional PCB-only mechanical holes.

## Newly rejected PCBKit library alternates
Two library records were inspected by requesting their actual KiCad footprint text, not just the catalogue descriptions:
- XKB Connection `X5621FV-2X12-C1524D7430`, LCSC C2684765: catalogue metadata says 24-pin, 15.24 mm row spacing, round-hole DIP socket, but PCBKit returns `Package_DIP:DIP-24_W8.89mm_SMDSocket_LongPads`; the footprint is `attr smd` with 24 SMD pads. It is not the claimed 15.24 mm THT footprint and is not suitable for U5.
- CONNFLY `DS1009-24AT1WX-0A2`, LCSC C72120: catalogue metadata says 24-pin, 15.24 mm row spacing, square-hole THT socket, but PCBKit returns the same `DIP-24_W8.89mm_SMDSocket_LongPads` footprint with `attr smd` and SMD pads. It is not suitable for U5.
- XKB listing: https://www.lcsc.com/product-detail/C2684765.html
- CONNFLY library record is discoverable in PCBKit parts library, but the returned footprint is the incompatible one described above.

## Existing CNC Tech candidate remains unqualified
- CNC Tech 245-24-1-06 / DigiKey 1175-2554-ND: rejected; manufacturer drawing requires Ø1.00 mm PCB hole versus the active 0.80 mm drill.
- CNC Tech 243-24-1-06 / DigiKey 1175-2551-ND: DigiKey Singapore lists S$0.55 each, S$0.448 at 20, 1,535 listed stock, 20-week standard lead time; THT, 24 positions, 15.24 mm rows, 2.54 mm pitch. Reviewed specifications do not state post diameter or recommended finished hole. Keep HOLD.
- DigiKey listing: https://www.digikey.sg/en/products/detail/cnc-tech/243-24-1-06/3441574

## Power jack and adapter
- CUI/Same Sky PJ-102A datasheet confirms the jack is specified for a 5.5 mm mating plug and a 2.0 mm centre pin. Datasheet source: https://www.rxelectronics.sg/datasheet/4c/pj-102a.pdf
- Do not infer that any generic 5.5 × 2.1 mm adapter plug is compatible. No complete regulated 8 V DC, at least 1 A, centre-positive supply with verified matching plug was qualified in this run. Adapter remains HOLD; use the current-limited bench supply for first bring-up.

## Current public sourcing snapshot
- Mouser Singapore Yageo MFR-25FBF52-10K: listed stock 126,557; S$0.136 qty 1, S$0.057 qty 10, S$0.042 qty 25, S$0.037 qty 100. Lead diameter 0.55 mm. https://www.mouser.sg/en/ProductDetail/YAGEO/MFR-25FBF52-10K
- Yuzu custom caps: US$1.10 per 1U below 45u; 20 keys = US$22. Shipping guide states US$15 to most destinations; Singapore average generally under one week after dispatch. Custom production up to 9 working days, with photo approval before shipment. Exact checkout shipping and local import charges remain unconfirmed. https://yuzukeycaps.com/custom-keycaps https://yuzukeycaps.com/guides/orders/shipping https://yuzukeycaps.com/faq
- Required key legends remain 0–9, A–F, R/G/S/X. Cherry profile and MX cross mount are the preferred specification; actual artwork proof remains unapproved.

## Enclosure artifact check
The active enclosure report and release enclosure report both return `ok: true`. Base 245.7 × 205.7 × 14.1 mm; top 250.0 × 210.0 × 40.0 mm; each fits the 256 mm printer envelope. The report records no modelled overlaps, full display sightlines, ZIF and connector access, keycap clearance, barrel-plug cable approach, and four M3 inserts/screws. Existing 8 Dec enclosure ZIP archives pass ZIP integrity tests. This is CAD/package validation only; no physical print or fit test was performed.

## Disposition
U5 remains HOLD; do not change its 0.80 mm drill or footprint based on catalogue metadata alone. The two PCBKit alternatives above are rejected because their actual returned footprints are SMD and 8.89 mm row-spacing. No schematic/PCB geometry, BOM quantity, workbook, inventory ownership, or purchase authorization changed. No orders or payments were made. Rev P remains first-prototype only, not production-approved.

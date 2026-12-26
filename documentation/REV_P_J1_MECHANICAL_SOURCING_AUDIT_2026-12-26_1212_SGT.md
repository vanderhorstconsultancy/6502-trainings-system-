# Rev P J1 mechanical and sourcing audit — 26 December 2026, 12:12 SGT

## Scope and authoritative source

Reopened PCBKit project “6502 Hexadecimal Microcomputer Trainer — Single Board Rev P”. No hardware source was edited.

Active source SHA-256:
- `board.kicad_pcb`: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- `DESIGN.md`: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`

Native `pcbkit check board.kicad_sch board.kicad_pcb --json --all`:
- 0 errors
- 4 warnings, all intentional board-only H1–H4 mounting-hole footprints
- Electrical parts-set coverage is incomplete: the checker lists many exact MPNs absent from the active parts set. This is not proof those parts are unobtainable; it prevents treating the parts set as a complete factory sourcing manifest.

## J1: Same Sky PJ-202AH — direct geometry inspection

The official Same Sky datasheet, revision 1.05 dated 24 July 2025, was downloaded and page 2 rendered from the manufacturer's PDF. Its “Recommended PCB Layout — Top View” shows three elongated plated slots with terminal 1 at the right, terminal 2 at the left, and terminal 3 at the lower position. The official drawing gives the terminal-centre pattern; the local footprint's pad centres, after the board's 180° placement rotation, align with the same left/right/lower arrangement and nominal centre spacing.

The active local footprint `parts.pretty/BarrelJack_Pin2mm_PJ-202AH.kicad_mod` currently defines:
- Pad 1: oval drill 1.6 × 1.0 mm
- Pad 2: oval drill 1.6 × 1.0 mm
- Pad 3: oval drill 1.0 × 1.6 mm

The official recommended drawing clearly uses longer slots than these local oval drills. The downloaded manufacturer PDF provides the recommended layout image, but a manufacturer-native CAD/footprint file was not retrieved and overlaid. Therefore this is a confirmed drill/slot-shape mismatch, not a fully dimensioned CAD-to-CAD comparison. **Do not fabricate J1 from the present footprint and do not guess replacement drill sizes.** Obtain Same Sky's official PCB footprint/CAD or compare a physical PJ-202AH sample against a controlled footprint revision before editing pads, copper clearances or fabrication outputs.

Manufacturer reference: https://www.sameskydevices.com/product/resource/pj-202ah.pdf

## Current Singapore sourcing observation for J1

DigiKey Singapore's current PJ-202AH listing shows:
- Exact MPN: Same Sky PJ-202AH (DigiKey CP-202AH-ND)
- Listed stock: 33,040
- Unit price: S$1.18 ex-GST at quantity 1; S$1.2862 including the displayed 9% GST
- Standard manufacturer lead time: 17 weeks

These are live listing observations, not a purchase or delivery guarantee. The exact part remains a suitable sourcing candidate, subject to the mechanical footprint qualification above.

Source: https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450

## Adapter and keycaps — current public pages

- AMPUL AM4262: listed at €5.86 ex-VAT, in stock, 8 V DC / 1 A, centre-positive, 5.5 × 2.1 mm plug. Its plug dimensions and polarity match the PJ-202AH mating specification. Output regulation/ripple under load, safety certification evidence applicable to this use, and Singapore delivered cost have not been independently qualified. Continue current-limited 8.0 V bench-supply bring-up; do not yet designate the adapter as approved.
  Source: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
- Yuzu custom keycaps: current public tier is US$1.10 per 1u below 45u; 20 custom 1u keys indicate US$22. Shipping page lists US$15 to most countries and Singapore delivery usually under a week after dispatch; exact checkout shipping and Singapore import/tax treatment remain to be confirmed. Custom sets are made to order with photo approval and up to 9 working days production. KAM is a uniform-height MX-compatible profile candidate, not an approved installed fit. Required legends and key placement still need a final artwork proof and physical clearance review.
  Sources: https://yuzukeycaps.com/custom-keycaps ; https://yuzukeycaps.com/guides/orders/shipping ; https://yuzukeycaps.com/faq

## Release disposition

**FABRICATION HOLD — first-prototype candidate only; not production approved.**

No changes to schematic, PCB, footprint, BOM quantities, Gerbers, enclosure geometry, workbook, order lists or inventory quantities. The enclosure project remains stale relative to the authoritative PCB; existing case outputs must not be printed until rebased and rechecked. Factory placement preview, H1–H4 treatment, incomplete parts-set mapping, purchasing workbook reconciliation, thermal/PDN measurements and physical first-article checks remain open.

No order, payment, factory upload or paid print job was made.

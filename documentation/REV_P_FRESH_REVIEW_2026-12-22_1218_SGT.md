# Rev P fresh verification and sourcing refresh — 22 Dec 2026, 12:18 SGT

## Scope and source of truth
- Repository: `vanderhorstconsultancy/6502-trainings-system-`, default branch `main`.
- GitHub HEAD confirmed before this note: `41e563b3a5433a279fe903535f78881973082b80`.
- PCBKit active electrical project: `pvooy7m2oxmlqdp6v`, root `board.kicad_sch` and `board.kicad_pcb`.
- PCBKit enclosure project: `pd3g6keqbojt7i36j`; keep separate from the current GitHub ASA enclosure package.
- No schematic, PCB, enclosure geometry, BOM, purchasing CSV, inventory checklist or workbook was modified in this review.

## Fresh native electrical check
Re-ran:
`pcbkit check board.kicad_sch board.kicad_pcb --json --all`

Result: **3 errors, 15 warnings**.

1. Schematic SW21 joined-contact error: B3F-1000 pins 1 and 3 are internally joined but are assigned RESET_N and GND respectively.
2. Schematic SW21 joined-contact error: pins 2 and 4 are internally joined but are assigned RESET_N and GND respectively.
3. PCB SW21 footprint-land error: custom `parts:PB_OMRON_B3F-1000` has land 3 under pad 2 and land 2 under pad 3. PCBKit recommends canonical `pcbkit:SW_PUSH_6mm_H4.3mm_PlungerNatural`.

The four extra PCB footprints H1–H4 are the four board-corner mounting holes and remain a mechanical-only parity/BOM disposition item. Eleven stacked-track warnings remain. No automatic pad swap or net correction was applied: the schematic's joined contact pairs, physical orientation, footprint pad numbering and routed copper must be reconciled as one controlled change, followed by PCBKit check and KiCad ERC/DRC.

The current custom footprint is `parts.pretty/PB_OMRON_B3F-1000.kicad_mod`. The active project still has no authoritative confirmation of SW21 pin-1 orientation for the factory placement preview.

## Fresh sourcing evidence

### B3F-1000 tactile switch
The previously recorded Element14 Singapore listing remains the candidate: ARATAS B3F-1000, S$0.4327 each including GST at 10+ quantity. Stock and lead-time indications on the listing are not a guarantee of fulfilment. Recheck quantity, actual dispatch and price at checkout. No BOM price was changed.

### B32 keytop compatibility
The current ARATAS manufacturer selector documentation explicitly lists B3F-1000 among compatible 6 × 6 mm switches for the B32 keytop family. The manufacturer's table distinguishes the available 4 × 4 mm, 6 mm round and D-type cap shapes; the small 4 × 4 mm option is listed in ivory, black, orange, yellow, blue, green, white and red. The manufacturer also says to mount the keytop after soldering to avoid heat deformation.
- Manufacturer selector: https://www.aratas.com/us-en/system/files/2025-06/ds_related_pdf/Y272-E1.pdf#page=17
- Manufacturer B32 datasheet: https://www.aratas.com/eu-en/system/files/datasheet_pdf/A077-E1.pdf

Element14 Singapore lists yellow B32-1030 at S$0.456 before GST / S$0.497 including GST at 10+ units, minimum/multiple 10, with a 30-week manufacturer standard lead time. This is a current listing but not a practical single-cap purchase recommendation. Listing: https://sg.element14.com/aratas/b32-1030/cap-yellow/dp/176439

The earlier RS Singapore B32-1000 five-pack listing (S$2.70 incl. GST) remains a sourcing lead from the prior review, but its live stock and price were not reconfirmed in this run. Do not mark any cap as ordered or fitted.

### Twenty custom keypad keycaps
Yuzu's current public pricing is US$1.10 per 1u for sets below 45u, so 20 × 1u is US$22 before shipping/tax. Its shipping page says US$15 to most destinations; Singapore delivery is usually under a week after dispatch, with 4–18 days typical across destinations. Production is made-to-order and may take up to 9 working days. Exact Singapore checkout cost, final artwork proof, physical MX-cross fit and installed-key clearance remain unconfirmed.
- Custom pricing/process: https://yuzukeycaps.com/custom-keycaps
- Shipping: https://yuzukeycaps.com/guides/orders/shipping

The fixed legends remain `0–9, A–F, R, G, S, X`. Treat Yuzu as the leading quote candidate, not an approved BOM or order line.

### External adapter
A new local candidate surfaced: SoundTeoh SPS-EU8, listed at S$20.40 including tax, 5 in stock on the product page when checked. It is a regulated multi-plug adapter with selectable outputs 3/5/6/9/12/15 V and 1.5 A maximum. The page does **not** specify the exact DC plug dimensions or polarity. It therefore remains unqualified; it cannot be assumed to fit the PJ-102A.
- Listing: https://soundteoh.sg/collections/ac-dc-adaptor/products/universal-stabilized-ac-dc-adaptor-1

The board requirement remains regulated 8 V DC preferred, 9 V fallback, at least 1 A, centre-positive, 5.5 mm OD × 2.00 mm ID plug for PJ-102A. Continue current-limited bench-supply bring-up; reject 2.1 mm and 2.5 mm plugs unless a separately verified mechanical adapter is designed and approved.

## Enclosure and manufacturing
The GitHub README describes a reinforced ASA enclosure with a 36/36 check report from 11 Dec. The separate PCBKit enclosure project remains the older PETG project and must not be conflated with that ASA package. Rebase and rerun enclosure mechanical, fit, clearance and thermal checks against the active board before printing.

The active electrical project continues to have the previously reported manufacturing limitations: 112 component instances / 81 grouped BOM lines; 116 through-hole placement rows (42 mapped rotations, 74 still requiring preview); SW21 orientation unresolved; H1–H4 absent from schematic/BOM parity; missing LCSC codes and supplier stock gaps. Bare-board plus manual sourcing/assembly remains the realistic current route. Inspect placement and rotation previews before any fabrication order.

## Disposition
- Release remains **HOLD — first prototype candidate only; not production-approved**.
- No orders, payments, fabrication uploads or irreversible external changes.
- No BOM, workbook, order-list or inventory update was made because the switch correction, H1–H4 treatment, adapter connector/polarity, keycap proof and delivered price remain unverified.
- Next: resolve SW21 symbol/net/footprint/copper as a single controlled engineering change; then rerun native PCBKit check and KiCad ERC/DRC, document H1–H4 as mechanical-only, and regenerate factory outputs.

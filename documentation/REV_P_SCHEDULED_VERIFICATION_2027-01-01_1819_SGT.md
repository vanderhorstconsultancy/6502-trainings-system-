# Rev P engineering and sourcing audit — 1 January 2027, 18:19 SGT

## Source state checked

- PCBKit authoritative project: `pvooy7m2oxmlqdp6v` (Single Board Rev P).
- GitHub repository: `vanderhorstconsultancy/6502-trainings-system-`, branch `main`; latest commit at start of this audit: `200bcf71f7a14a811279fa28ecda8aac7eba8a1f`.
- Active PCB SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`.
- Active schematic SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`.
- Active DESIGN.md SHA-256: `8c6928f9730296edff09d9bcff42d449786ccce0626f69b94a8bd2bb6fe0c8c5`.
- No active electrical source or procurement quantity was changed.

## J1 footprint: useful canonical footprint found; still not a safe drop-in

The live PCBKit parts set exposes its canonical footprint through `pcbkit parts show pj_202ah --footprint`: `BarrelJack_CUI_PJ-202AH_Horizontal`. It uses the manufacturer slot sizes: pad 1 3.50 × 1.00 mm, pad 2 3.00 × 1.00 mm, pad 3 1.00 × 3.00 mm. This is materially better evidence than the active local footprint, which PCBKit rejects because its drills are undersized.

A disposable board-copy placement trial found the canonical footprint can be oriented at 90° with origin (211.3, 175.0) mm so its three pad centres coincide with the existing J1 centres: pin 1 (225.0,175.0), pin 2 (219.0,175.0), pin 3 (222.0,179.7) mm. The active PCB was not touched.

The first disposable DRC screening is **not a valid pass**: the temporary replacement script did not preserve pad net assignments in the generated copy, and the enlarged plated slots also interact with existing tracks/zones and solder-mask clearances around J1. The trial therefore cannot be used as sign-off. It does, however, confirm the next task is a local J1 copper/zone/mask redesign around the canonical slots, preserving pin centres and net identities, followed by correct net-preserving reattachment and full DRC. The active native checker still reports one hard J1 `footprint_holes` error; factory status remains `missing`.

Manufacturer source: [Same Sky PJ-202AH datasheet rev 1.05, 24 July 2025](https://www.sameskydevices.com/product/resource/pj-202ah.pdf). The datasheet distinguishes its 2.0 mm jack centre contact from the mating 5.5 × 2.1 mm plug standard.

## Fresh keycap source comparison

A new and materially better source was found: [Akko Europe Love Keycaps](https://akkogear.eu/products/love-keycaps) shows **€7.13 including tax**, **in stock**, Cherry profile, 21 blank transparent PC caps, and explicitly includes Singapore in its supported default-warehouse destinations. This is stronger fulfilment evidence than the Akko global SGD catalogue (S$11.51 / in-stock) because the global individual product page still says waitlist/out of stock.

The EU listing's exact 21-cap unit-size composition and Singapore shipping charge are not stated in the fetched product text; all caps are blank, so it does not solve the required legends (0–9, A–F, R, G, S, X). It is now the leading low-cost physical-cap candidate, but not approved for purchase or BOM change until cap sizes, MX stem compatibility, installed clearance and a legend method are established.

Sources: [Akko EU product and shipping details](https://akkogear.eu/products/love-keycaps) · [Akko global SGD catalogue](https://en.akkogear.com/store/?wmc-currency=SGD) · [global product page](https://en.akkogear.com/product/akko-love-keycaps/).

## Adapter and enclosure

- AMPUL AM4262 remains listed at €5.86 excl. VAT, in stock, 8 V DC / 1 A, centre-positive, 5.5 × 2.1 mm plug, 100–240 V AC input, IP22. It is nominally connector-compatible with PJ-202AH, but the product page does not provide sufficient loaded regulation/ripple data. Singapore landed cost and suitability documentation remain unqualified. Use current-limited 8.0 V bench power for first bring-up. [Supplier listing](https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm).
- The separate enclosure project remains PETG with modelled U10 hotspot 91.8°C at 50°C ambient against an 85°C model limit; this is not a physical thermal measurement. ASA/PETG documentation conflict remains. Do not print until source/material reconciliation and physical thermal/fit tests.

## Release and records

The active native board check still reports one hard J1 footprint-hole error and 68 unresolved component-card coverage items; the input-current-dependent VIN_PROTECTED check remains partial. Factory package status is missing. The stale legacy `verify_rev_p.py` remains unsuitable as a release gate until reconciled to the current design.

No BOM, order list, inventory checklist, workbook, Gerbers, enclosure geometry, active schematic or active PCB was changed. Full landed project cost below S$250 remains unproven. No orders, payments, manufacturing uploads or print jobs.

**Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.**

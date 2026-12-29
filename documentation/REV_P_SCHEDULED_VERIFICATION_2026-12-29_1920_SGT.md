# Rev P scheduled verification — 29 December 2026, 19:20 SGT

## Scope and source state

Reopened the PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v`, its saved project status, the enclosure project `pd3g6keqbojt7i36j`, and GitHub `main`.

- GitHub `main` latest commit at start of this run: `996c67afa4da1d2f406b90ab81fe291e53ac5ee1`.
- Active PCB SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`.
- Active schematic SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`.
- Active design notes SHA-256: `6b2d23a971f0bcb7906d5f40ceeafe971b25c19eebd9b4dc6bb7de556e664ba2`.
- Manufacturing BOM SHA-256: `f8d0e66d0cb0756e3576bbd53c694a72112c502dce67d70d746728b08e410874`.
- Canonical seven-sheet workbook SHA-256 in the active PCBKit project: `a6cf24071f627b45fcc96a3e250bc3d1717c82412e2c1217ed5631ea5b8bf59d`.

The active electrical sources and BOM were not edited. The workbook remains the canonical copy; its SHA-256 is a local file hash, not a Git blob SHA.

## J1: mechanical qualification remains open

The current BOM identifies J1 as Same Sky PJ-202AH / JLCPCB C7435395. The active PCB's pad/net intent remains:

- Pad 1: VIN_RAW
- Pad 2: GND
- Pad 3: intentionally unconnected normally-closed switched contact

The existing pad centres and terminal orientation were previously checked against the manufacturer drawing. The unresolved issue is the active local footprint's plated-hole/terminal geometry, not the mating plug's nominal size. The official PJ-202AH drawing shows the recommended PCB layout; the drawing must be compared at full scale or via manufacturer CAD/sample before changing drills or lands. Do not infer slot sizes from the drawing's terminal-position dimensions.

The official datasheet confirms the jack's actual centre pin is Ø2.0 mm and the mating plug standard is 5.5 mm OD / 2.1 mm ID. These are complementary specifications. The JLCPCB listing states its parts are held in the JLCPCB library for PCBA and cannot be shipped separately; its listed US$1.306 one-piece figure is therefore not a standalone component purchase quote.

No footprint substitution or copper edit was made. The separate pin-mapped J1 trial, copper/mask/edge/enclosure review and full DRC remain required.

## Current public sourcing refresh

- **J1:** DigiKey Singapore lists PJ-202AH at S$1.18 each before GST, with a 17-week manufacturer standard lead time; the page's stock count is a snapshot and is not reserved. JLCPCB lists C7435395 at US$1.306 for one, but explicitly says the part cannot be shipped separately from its PCBA library.
- **Adapter:** AMPUL AM4262 listing shows €5.86 excluding VAT and in-stock status, 8 V DC / 1 A, centre-positive, 5.5 × 2.1 mm, 1 m cable and IP22. This confirms nominal voltage, current, polarity and connector dimensions only. No output-ripple or loaded-regulation test evidence was found, and the listed delivery options/prices are not a Singapore landed quote. Keep first power-up on a current-limited 8.0 V bench supply; adapter remains unqualified.
- **Keycaps:** Yuzu custom pricing page currently lists US$1.10 per 1u below 45u, so 20 × 1u calculates to US$22 before shipping and import charges. The FAQ says custom sets are made from 10 keys, so 20 qualifies. Shipping page says US$15 to most countries but the exact Singapore checkout and any local import fees remain to be confirmed. KAM remains the preferred profile candidate; the exact 20 legends, photo proof, MX stem fit and installed case/adjacent-key clearance are not approved.

## Enclosure and manufacturing

The separate enclosure project remains CAD-only. Its previous active dated outputs and 28/28 CAD geometry result do not constitute physical fit or thermal qualification. The recorded U10 hotspot of 91.8°C remains above the stated PETG 70°C softening reference. Do not print until the thermal path and material are resolved and checked physically.

The latest recorded open manufacturing tasks remain: 69 factory placement previews, H1–H4 mechanical-hole treatment, Y2 physical identity/1 MHz TTL measurement, custom KiCad `parts` library configuration, component-card coverage and the J1 footprint trial.

## Verification limitation this run

A new whole-project error-only PCBKit check was started but was still running after more than a minute; no new completed native-check result is claimed here. Use the last completed project record for the prior finding (one J1 hard error, zero PCB warnings, zero schematic electrical findings; KiCad local-library warnings remain). The active PCB and schematic hashes above were independently read from the files in this run.

## Disposition

**ENGINEERING CANDIDATE — FABRICATION HOLD.**

No BOM quantity, electrical source, workbook cell, Gerber, enclosure geometry or order list was changed. No purchases, payments, supplier contact, factory quote/order, manufacturing upload, printing or other irreversible external action occurred.

### Current public references

- Same Sky PJ-202AH datasheet: https://www.sameskydevices.com/product/resource/pj-202ah.pdf
- DigiKey Singapore PJ-202AH: https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450
- JLCPCB C7435395 (PCBA library only): https://jlcpcb.com/partdetail/CUI-PJ202AH/C7435395
- AMPUL AM4262: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
- Yuzu custom keycaps and pricing: https://yuzukeycaps.com/custom-keycaps
- Yuzu shipping and import guidance: https://yuzukeycaps.com/guides/orders/shipping
- Yuzu custom-order FAQ: https://yuzukeycaps.com/faq


## Workbook byte verification addendum

Downloaded the GitHub raw workbook and compared it byte-for-byte with the active PCBKit canonical workbook: both are 36,876 bytes and have SHA-256 `a6cf24071f627b45fcc96a3e250bc3d1717c82412e2c1217ed5631ea5b8bf59d`. Git `hash-object` on the local copy returns blob SHA `5293ed3bfa8216a475e2bf203694a7f32ace15cb`, matching the GitHub file blob SHA. The canonical workbook is therefore confirmed synchronized in this run.

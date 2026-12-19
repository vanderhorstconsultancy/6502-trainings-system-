# Rev P verification and sourcing refresh — 19 December 2026, 08:13 SGT

This is a fresh check of the active PCBKit project and current public supplier listings. It is not a production release or purchase approval.

## Active design and checks

- PCBKit project: `pvooy7m2oxmlqdp6v`, **6502 Hexadecimal Microcomputer Trainer — Single Board Rev P**.
- Active source SHA-256 remains:
  - `board.kicad_sch`: `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`
  - `board.kicad_pcb`: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`
- PCBKit explicit schematic check: no syntax problems; ERC reports no violations.
- PCBKit explicit active-root board check: no syntax problems; DRC reports no violations and nothing unconnected. Its schematic/PCB comparison reports only H1–H4, the four intentional PCB-only mounting-hole footprints.
- Independent guard `python scripts/verify_rev_p_current.py board.kicad_pcb`: PASS for two copper layers, 240 × 200 mm outline, CPU/ACIA clocks, EEPROM write protection, power path, TTL UART and 40 passive/fuse references.
- Independent KiCad CLI run: ERC reports 0 errors and 23 warnings; DRC reports 0 unconnected pads and 0 footprint errors, plus 22 warnings that the local `parts` footprint library is not enabled in the CLI's global library configuration. A separate CLI schematic-parity pass reports 38 diagnostics, predominantly schematic pins represented as unconnected/no-net pads; do not claim CLI schematic parity is clean. The PCBKit comparator's four mounting-hole-only result is recorded separately.

## Enclosure

Explicit active-board check: **36/36 checks pass**.

- Board: 240.0 × 200.0 × 1.6 mm.
- ASA base: 245.7 × 205.7 × 14.1 mm.
- ASA top: 250.0 × 210.0 × 40.0 mm.
- Both printed parts fit the 256 mm printer envelope.
- Largest modelled overlap: 0.0000 mm³.
- Minimum top-to-Aavid 523002B00000G heatsink clearance: 2.50 mm.
- ZIF lever, all eight display sightlines, J3/J4/JP1 access, 1U keycap envelope, barrel-plug access and M3 insert/screw checks pass.

This is CAD verification only. Printed fit, material strength, airflow and operating temperature remain untested.

## Fresh manufacturing export

Generated from the active root PCB:

https://pcbkit.io/api/downloads/d6161ac4-0458-4195-afc0-a33cb9791c3a/board-fab.zip

- 2 copper layers; 240 × 200 mm closed outline; 10 Gerbers.
- 1,012 plated holes (including 3 slots); 64 non-plated holes.
- 112 component placements (109 top, 3 bottom); 81 grouped BOM lines.
- 46/112 parts lack JLCPCB/LCSC assembly codes: this is a bare-board/manual-sourcing package, not turnkey assembly.
- Downloaded ZIP passed `unzip -t`: all 14 entries valid.
- Independent KiCad `pcbnew` comparison of fresh `board-CPL.csv` against active PCB: **112/112 references matched**, with zero missing references, coordinate mismatches, rotation mismatches or side mismatches. The four PCB-only footprints are H1–H4. Numeric CPL validation does not replace visual inspection of the factory-rendered component and polarity preview.

## Sourcing refresh

### U5 — 24-pin ACIA socket

The E-TEC LOP-624-S083-95 remains the only surfaced candidate with manufacturer documentation explicitly matching the active 0.80 mm recommended PCB drill, 15.24 mm row spacing and 2.54 mm pitch.

New public supply lead:
- RS Taiwan listing shows one tube of 18 in stock at TWD 2,206.80 ex tax (TWD 122.60 each): https://twen.rs-online.com/web/b/e-tec/?pn=3
- RS Singapore still lists the same part unavailable and says it may be removed from range: https://sg.rs-online.com/web/p/dil-sockets/6154967
- Enrgtech lists US$6.95 each at 18, pre-order, but its page also says it is not currently in stock: https://us.enrgtechglobal.com/product/dil-sockets/ET14136318/lop-624-s083-95

The Taiwan RS result is a meaningful overseas lead, not a Singapore landed quote. Confirm export eligibility, actual deliverable quantity, freight, taxes and delivery before changing HOLD. Do not substitute XFCN/XKB library candidates: their available footprints are SMD and/or the wrong row spacing.

### Custom keycaps

Yuzu's current public page lists US$1.10 per 1U below 45u. Twenty custom 1U caps are US$22; published shipping is US$15 to most destinations, an indicative US$37 before Singapore-specific checkout adjustments or local import charges:
- https://yuzukeycaps.com/custom-keycaps
- https://yuzukeycaps.com/guides/orders/shipping

Production is up to 9 working days, custom caps receive a photo proof before shipping, and Singapore delivery is usually under a week after dispatch (general delivery range 4–18 days). The required legends remain `0–9, A–F, R, G, S, X`. Still require confirmation of MX-cross stem, selected profile, exact 20-key proof and checkout total. No order approved.

### Power adapter

No exact Singapore-stocked adapter was found. Requirement remains regulated 8 V DC, at least 1 A, centre-positive, exact 5.5 mm OD × 2.0 mm ID plug for CUI PJ-102A. Fresh 8 V/1 A listings found have 2.1 mm or 2.5 mm centre openings and are rejected. Continue using the current-limited bench supply for initial bring-up; do not alter the jack or plug requirement without a design decision.

## Release and purchasing status

No electrical design geometry, BOM quantities, inventory ownership, order lists or workbook values were changed. No purchase, payment or irreversible external action was made. The active PCBKit folder is not a Git repository; this record is committed separately to GitHub main. The workbook in the active PCBKit purchasing folder was not modified.

## Remaining first-article gates

1. Confirm a deliverable U5 quote with Singapore landed cost or explicit overseas shipping/tax.
2. Qualify the exact 8 V / ≥1 A / 5.5 × 2.0 mm centre-positive adapter.
3. Obtain and approve the exact 20-key artwork and stem/profile proof.
4. Inspect factory-rendered component orientation and polarity.
5. Print and physically fit the ASA enclosure.
6. Measure L7805/heatsink/case temperatures and +5 V ripple at MAX7219 U6 under full load; validate CPU/ACIA clocks, UART, keypad, display and EEPROM read/write timing.

**Disposition: first-prototype candidate only; not production-approved and not turnkey-assembly-ready.**

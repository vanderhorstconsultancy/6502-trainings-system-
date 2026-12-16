# Rev P active-root verification and sourcing update — 17 Dec 2026, 07:16 SGT

## Scope and identity
- PCBKit project: `pvooy7m2oxmlqdp6v` (6502 Hexadecimal Microcomputer Trainer — Single Board Rev P).
- Active files explicitly checked: root `board.kicad_pcb` and `board.kicad_sch`; not archived trial boards.
- PCB SHA-256: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`.
- Schematic SHA-256: `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`.
- Repository head observed before this audit: `49bd651814bb98fb56c89eda5e5fa3da463cd852`.

## Fresh electrical checks
- PCBKit's native check tool failed internally on this run.
- Independent KiCad CLI 10.0.8 completed on the active root files.
- PCB DRC: 22 warnings, all `lib_footprint_issues` because the CLI user's configuration does not enable the project-local `parts` footprint library; zero unconnected pads and zero footprint errors. No electrical/geometry DRC errors were reported in the output.
- Schematic ERC: 23 warnings, all `footprint_link_issues` because the CLI configuration does not include the project-local `parts` library (and one empty library reference); zero ERC errors.
- PCBKit's PCB check additionally reported four extra PCB footprints H1–H4, at the four board corners, which are the intentional mechanical mounting holes. This is a known schematic/PCB comparison difference, not an electrical net mismatch.
- Do not describe these CLI reports as warning-free. Configure the local library tables in a controlled KiCad CLI profile and repeat before assembly release.

## Fresh heat and PDN analysis
PCBKit normal-detail analysis completed on root `board.kicad_pcb`:
- Heat: U10 L7805ABV board temperature 93.2 °C at 50 °C still-air ambient; estimated U10 dissipation 1.13 W. Model reference limit is 85 °C. The model also reports the outside of the Aavid 523002B00000G heatsink at about 93 °C in its enclosure scenario. These are model outputs, not measurements; regulator junction temperature is higher than board temperature.
- PDN: +5 V peak 3.2 Ω at 37.6 MHz at MAX7219 U6 against a 1.64 Ω target (1.9×); a 152 mA step corresponds to 487 mV in the model. C29's loop is 4.6 nH and its modelled resonance is 50 MHz. Nearest +5 V bypass distances flagged: U13 28.4 mm, U3 13 mm, U1 9.39 mm, U5 9.94 mm, U7/U8 8.39 mm, U9 10.8 mm.
- These remain simulation concerns requiring first-article thermal and oscilloscope measurements; no copper or component changes were made.

## Fresh enclosure check
PCBKit enclosure check completed: **ALL 36 CHECKS PASS**.
- Board 240 × 200 × 1.6 mm.
- ASA base 245.7 × 205.7 × 14.1 mm; top 250 × 210 × 40 mm; both within 256 mm printer envelope.
- Zero modelled overlaps; minimum top-to-Aavid heatsink clearance 2.50 mm.
- ZIF access, all eight display sightlines, connectors, barrel plug/cable, 18 mm 1U keycap clearance, M3 inserts and M3 × 8 screws pass the CAD checks.
- Physical printing, tolerance, strength, fit and temperature still require validation.

## Sourcing snapshot (public listings checked 17 Dec 2026)
- Keycaps: Krome direct custom Cherry text-keycap page currently states £3.00 each; collection page currently displays £3.60. Both describe individual 1U PBT Cherry-profile MX-style caps with UV-printed text and R1–R4 selection. For budgeting, use the conservative collection figure £3.60 × 20 = £72 before shipping/tax, but mark it **indicative, not a delivered quote**. Exact 20 legends remain 0–9, A–F, R, G, S, X. Request artwork proof and consistent row profile before approval. Links: https://www.kromekeycaps.com/collections/cyo-individual-keycaps/products/create-your-own-custom-cherry-text-keycap and https://www.kromekeycaps.com/collections/cyo-individual-keycaps
- U5 socket: E-TEC LOP-624-S083-95 is 24-way, 2.54 mm pitch, 15.24 mm row width, through-hole turned-pin; RS Singapore says currently unavailable. Enrgtech lists tube quantity 18 at £5.05 each ex VAT (£90.90 total), pre-order/lead time to be confirmed. Not economical/qualified for a single prototype. Links: https://sg.rs-online.com/web/p/dil-sockets/6154967 and https://www.enrgtech.co.uk/product/dil-sockets/ET14136318/LOP-624-S083-95
- Adapter remains unresolved: retain README/design requirement of regulated 8 V DC preferred (9 V fallback), at least 1 A, centre-positive, exact 5.5 mm OD / 2.0 mm ID plug for CUI PJ-102A. No adapter SKU qualified. Do not substitute 2.1 or 2.5 mm plugs.

## Release and document disposition
- No PCB, schematic, BOM, supplier order list, inventory CSV, workbook, enclosure source or manufacturing package was modified.
- No order, payment, supplier commitment or irreversible external action was made.
- Existing purchasing/release snapshots need controlled reconciliation; do not overwrite historical manufacturing or dated order packs.
- Previous manufacturing audit reported 112 placements with 46 missing LCSC/JLCPCB codes; recheck the active export before any assembly order.
- Status remains **controlled first-prototype candidate only — not approved for production or turnkey assembly**.
- Open risks: U10 thermal margin, +5 V PDN peak, exact adapter, economical U5 socket, keycap proof/delivered cost, factory placement-code mapping, and physical CPU/ACIA clocks, UART, keypad, display, EEPROM write/readback, rail ripple and enclosure tests.

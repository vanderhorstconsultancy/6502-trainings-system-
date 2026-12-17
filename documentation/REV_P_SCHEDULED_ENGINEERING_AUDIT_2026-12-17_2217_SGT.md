# Rev P scheduled engineering and sourcing audit — 17 December 2026, 22:17 SGT

## Source review

PCBKit project: `pvooy7m2oxmlqdp6v` (Single Board Rev P). GitHub branch: `main`.

Active source hashes:
- `board.kicad_pcb`: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`
- `board.kicad_sch`: `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`

The user's decision is unchanged: retain the existing J1/F1/D1/D3/U10 L7805 power path and use a current-limited bench supply for the first article. Do not redesign the circuit. First-power procedure and staged limits are recorded in PCBKit `DESIGN.md`.

## Fresh checks

- KiCad 10 DRC rerun: 22 warnings, all `lib_footprint_issues` because local `parts` footprint library nickname is not enabled in the sandbox configuration. Zero unconnected pads and zero footprint errors. This is not a target-workstation clean report.
- Schematic/PCB parity: 112 schematic components, 116 board footprints (four intentional mounting holes H1–H4), 542 connected pins, 34 explicit NC pads, zero shared-pad net mismatches.
- `manufacturing/BOM_missing_MPN.csv` contains header only. R11 is Yageo MFR-25FBF52-10K, LCSC C1519255. Older order-readiness text that says R11 is unassigned is stale.
- Current BOM, workbook and order lists exist, but supplier stock/prices remain a dated snapshot rather than fully revalidated live quotes.
- Current board-fab ZIP passes `unzip -t`; SHA-256 `2e71ba3a9e0a4b22599f0e436f2e132fe1e380bc539813a0db1e3534799be39d` matches the archived checksum.
- Reinforced ASA enclosure CAD report records closed solids, printer-bed fit, known board-part heights, zero modelled overlaps, ZIF/display/connector access, and 2.50 mm roof-to-heatsink clearance. Actual print fit, tolerance, airflow and thermal performance are untested.
- 46/112 parts lack LCSC/JLCPCB codes; the package is for bare-board fabrication and hand assembly/owner-supplied parts, not turnkey assembly.

## Current sourcing research

- Adapter requirement remains regulated 8 V DC, at least 1 A, centre-positive, 5.5 mm OD × 2.00 mm ID to fit CUI PJ-102A. No exact qualified SKU found in this run. Search results with 2.1 mm centre pins are incompatible and are not approved substitutes. This does not block bench bring-up.
- Required caps remain 20 × 1U with legends 0–9, A–F, R, G, S, X and MX-cross stems. Yuzu Keycaps' custom page lists US$1.10/u below 45u, indicative US$22 for 20 before shipping/tax. Exact MX stem fit, legend proof, order handling and delivered Singapore price are not confirmed. Treat as a quote lead only: https://yuzukeycaps.com/custom-keycaps
- Krome Keycaps offers individual blank PBT 1U caps compatible with Cherry MX stems, but blank caps do not satisfy the required legends and delivered Singapore cost was not established: https://www.kromekeycaps.com/products/single-blank-cherry-pbt-keycaps-choose-any-row

## Open prototype risks

1. Inspect factory Gerber preview before any PCB order.
2. Measure U10/heatsink/PCB/ASA temperatures at 8.0 V and maximum display load.
3. Measure +5 V ripple at MAX7219 U6 under maximum display load.
4. Physically verify clocks, reset, UART, keypad, displays, EEPROM timing/readback.
5. Print and fit the ASA case; validate hardware tolerances and heatsink airflow.
6. Resolve the exact adapter and confirm a keycap proof/quote before buying those items.
7. Configure the local custom footprint library on the target KiCad workstation and rerun ERC/DRC there.

No PCB, schematic, Gerber, enclosure geometry, BOM, workbook, order list or inventory was changed in this audit. No orders, payments or irreversible external changes were made. This remains a first-prototype candidate, not production-approved.

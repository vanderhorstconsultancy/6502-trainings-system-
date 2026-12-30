# Rev P generator, BOM and J1 alignment recheck — 31 December 2026, 00:20 SGT

## Source state reviewed first

- GitHub repository: `vanderhorstconsultancy/6502-trainings-system-`, branch `main`; latest verified head before this report: `b61415ff10b1d7073b181a787e9c08982a131ee1`.
- PCBKit active project: `pvooy7m2oxmlqdp6v` (Single Board Rev P); enclosure project: `pd3g6keqbojt7i36j`.
- Active PCB SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`.
- Active schematic SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`.
- Canonical purchasing BOM SHA-256: `f8d0e66d0cb0756e3576bbd53c694a72112c502dce67d70d746728b08e410874`.
- Canonical seven-sheet workbook SHA-256: `a6cf24071f627b45fcc96a3e250bc3d1717c82412e2c1217ed5631ea5b8bf59d`.

## Fresh active schematic and PCB check

- PCBKit native check: PCB **1 error, 0 warnings**; schematic **0 errors, 0 warnings**.
- The sole PCB error is J1's PJ-202AH plated-slot geometry. Current holes remain 1.60 × 1.00 mm (pads 1 and 2) and 1.00 × 1.60 mm (pad 3); the part card requires 3.50 × 1.00 mm, 3.00 × 1.00 mm and 1.00 × 3.00 mm.
- Enabled DRC coverage: 41/41 checks evaluated. Track-width coverage remains partial because `VIN_PROTECTED` design current is unspecified. The 68 missing-card proximity checks remain incomplete; they are evidence/card-coverage gaps, not 68 additional PCB DRC errors.
- Active board and schematic hashes did not change.

## J1 footprint alignment analysis

The PCBKit parts set exports the canonical footprint `BarrelJack_CUI_PJ-202AH_Horizontal`. Its pad centres in footprint coordinates are (0,13.7), (0,7.7) and (-4.7,10.7) mm; recommended drills are 3.5 × 1.0 mm, 3.0 × 1.0 mm and 1.0 × 3.0 mm, with lands 4.5 × 2.0 mm, 4.0 × 2.0 mm and 2.0 × 4.0 mm.

A KiCad API transform was independently checked: footprint origin (211.3,175.0) mm and rotation 90° places pads exactly at the active board centres (225.0,175.0), (219.0,175.0) and (222.0,179.7) mm. This is a centre-alignment calculation only. The larger copper lands still require coordinated track/zone, hole, mask and silkscreen redesign. A disposable raw KiCad replacement attempt did not preserve all net metadata, so its total DRC count is not treated as a qualified result. Do not apply the footprint to the active board.

## Generator and purchasing reconciliation

The PCBKit project source `scripts/design.py` was corrected for:
- J1: Same Sky PJ-202AH, local active symbol/footprint identity, MPN PJ-202AH and LCSC C7435395.
- SW21: pins 1/3 RESET_N and pins 2/4 GND.
- Power/reset descriptions and clock notes: Y2 is the user-owned 1.000 MHz TTL oscillator directly driving CPU PHI0_IN; Y1 1.8432 MHz passes through two cascaded divide-by-two stages to 460.8 kHz ACIA_CLK.

Python compilation passed. A disposable copy of `scripts/export_bom.py` produced 81 grouped rows and 112 unique references. J1 resolved to PJ-202AH / C7435395; SW21 remained B3F-1000; Y2 is the only no-MPN item and is user-owned.

A new output-only `scripts/reconcile_bom.py` was tested against the canonical purchasing BOM. It matched all 112 references, found zero identity conflicts and preserved supplier, ownership, purchase-status and notes fields. The candidate had zero semantic cell differences from the canonical BOM. Therefore the BOM, supplier order lists, inventory checklist and workbook were not changed.

## Current public sourcing snapshot

- Same Sky PJ-202AH datasheet rev 1.05 is dated 24 July 2025 and specifies the recommended PCB layout. DigiKey Singapore lists PJ-202AH at S$1.18 ex-GST each, with a displayed 17-week standard lead time. Stock and price are snapshots, not delivery guarantees. Sources: https://www.sameskydevices.com/product/resource/pj-202ah.pdf and https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450
- AMPUL AM4262 is listed at EUR 5.86 ex-VAT, 8 V DC / 1 A / 8 W, centre-positive, 5.5 × 2.1 mm plug and 1 m cable. Loaded regulation/ripple, safety evidence and Singapore landed cost remain unqualified. Source: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
- Yuzu custom keycaps remain a KAM/MX-cross candidate: 20 × 1U at US$1.10 each = US$22; shipping is US$15 to most destinations and Singapore is usually under a week after dispatch. Production takes up to 9 working days and custom sets get photo approval before shipping. Exact checkout/import charges, 20-legend artwork proof and installed clearance remain open. Sources: https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/guides/orders/shipping

## Enclosure and release

The separate PETG enclosure project still records 28/28 CAD checks and saved STEP/GLB/STL/3MF outputs. The modelled U10 hotspot remains 91.8 °C at 50 °C ambient versus the stated PETG 70 °C softening reference. Physical fit/thermal testing and PETG-versus-ASA decision remain open. Do not print.

**Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.**

No active schematic, PCB, BOM, workbook, order list, inventory record, Gerber, factory package or enclosure geometry was changed. No orders, payments, factory submissions or print jobs were made.

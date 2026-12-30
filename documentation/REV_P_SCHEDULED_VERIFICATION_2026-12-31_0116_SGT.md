# Rev P scheduled verification — 31 December 2026, 01:16 SGT

## Source state reviewed before changes

- GitHub repository: `vanderhorstconsultancy/6502-trainings-system-`, branch `main`; latest observed commit before this report: `2fadcabe9a7c838e766cbe518549d23536a796c3`.
- PCBKit active single-board project: `pvooy7m2oxmlqdp6v`; separate enclosure project: `pd3g6keqbojt7i36j`.
- Active PCB SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`.
- Active schematic SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`.
- Canonical purchasing BOM and seven-sheet workbook remain unchanged; the earlier verified BOM reconciliation reported 112 references, zero identity conflicts and zero semantic cell differences.

## Fresh electrical and geometry checks

- Fresh PCBKit native check: PCB **1 error / 0 warnings**; schematic **0 errors / 0 warnings**.
- Sole PCB error: J1 Same Sky PJ-202AH plated-slot geometry. Existing holes are 1.60 × 1.00 mm on pads 1 and 2 and 1.00 × 1.60 mm on pad 3. The component card requires 3.50 × 1.00 mm, 3.00 × 1.00 mm and 1.00 × 3.00 mm respectively. No active-board edit was made.
- Fresh KiCad 10.0.9 schematic netlist export confirms J1 pin 1 = `VIN_RAW`, pin 2 = `GND`, pin 3 = explicit no-connect; SW21 pins 1/3 = `RESET_N`, pins 2/4 = `GND`.
- Active PCB and schematic hashes are unchanged from the prior verified source snapshot.

## Documentation corrections made in PCBKit

- Corrected the stale power note in `scripts/design.py`: 8.0 V is the first-bring-up target; 9–12 V is not an approved adapter range; heatsink note now identifies Aavid 523002B00000G, matching the active enclosure design references.
- Corrected the CPU/system-bus note: Y2 1.000 MHz drives CPU PHI0 directly; Y1 1.8432 MHz is divided by two twice to 460.8 kHz for ACIA clocking.
- Corrected remaining 9 V fallback language in root `DESIGN.md`.
- `python -m py_compile scripts/design.py` passed. No generator was run. No schematic, PCB, BOM, workbook, order list, inventory record, Gerber or enclosure geometry was regenerated or overwritten.

## Current public sourcing snapshot

- Same Sky PJ-202AH: DigiKey Singapore lists S$1.18 ex-GST / S$1.2862 incl. GST each, displayed stock 33,547 and 17-week standard lead time. Price/stock are live-listing snapshots, not delivery guarantees. https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450
- AMPUL AM4262: €5.86 ex-VAT; 8 V DC / 1 A / 8 W; centre-positive 5.5 × 2.1 mm plug; 1 m cable. It is connector-compatible with the design target, but loaded regulation/ripple, safety evidence for this application and Singapore landed cost remain unqualified. https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
- Yuzu custom keycaps: US$1.10 per 1U below 45 units, so 20 keys indicate US$22; shipping is US$15 to most destinations and Singapore is usually under a week after dispatch. Production is up to 9 working days and custom sets receive photo approval. Exact checkout price, exact 20-legend proof, profile and installed clearance remain open. https://yuzukeycaps.com/custom-keycaps https://yuzukeycaps.com/guides/orders/shipping

## Enclosure and release

- Separate enclosure project remains unsynchronized with the active board. Its current CAD report records 28/28 checks, but its modelled U10 hotspot remains 91.8 °C at 50 °C ambient against the stated PETG 70 °C softening reference. The root `DESIGN.md` also describes an ASA case and an older 36-check model. Resolve the authoritative enclosure/material mismatch and thermal risk before any print.
- The existing 68 component-card coverage gaps and unspecified `VIN_PROTECTED` current remain open; these are not 68 extra PCB DRC errors.
- Historical release-status entries are superseded by the dated PCBKit addendum. Overall disposition remains **ENGINEERING CANDIDATE — FABRICATION HOLD**.

No purchases, payments, factory uploads, manufacturing submissions or print jobs were made.

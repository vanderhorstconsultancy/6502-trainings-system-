# Rev P live-source recheck — 2026-12-30 19:20 SGT

## Scope
Re-read the active PCBKit Single Board Rev P project and GitHub main before making changes. No hardware, BOM, workbook, or manufacturing output was modified.

## PCBKit live state
Project: `pvooy7m2oxmlqdp6v` — 6502 Hexadecimal Microcomputer Trainer — Single Board Rev P.

Fresh command: `pcbkit check board.kicad_pcb board.kicad_sch --json`.

- PCB: 1 hard error, 0 warnings.
- DRC coverage: 41/41 enabled checks evaluated.
- The one error is J1 (PJ-202AH) plated-slot geometry. Current holes are 1.60 x 1.00 mm; the part requires 3.50 x 1.00 mm, 3.00 x 1.00 mm, and 3.00 x 1.00 mm.
- VIN_PROTECTED track-width check is partial because its design current is unspecified.
- 68 component-card proximity checks are unresolved because the required cards are missing.
- Active schematic netlist confirms J1 pin 1=VIN_RAW, pin 2=GND, pin 3 unconnected.
- Active schematic netlist confirms SW21 pins 1 and 3=RESET_N; pins 2 and 4=GND.

## BOM generator discrepancy
The live `scripts/design.py` remains stale:
- J1 metadata still names PJ-102A / C20518877, while the active schematic and existing `manufacturing/BOM.csv` identify PJ-202AH / C7435395.
- SW21 generator pins still assign 1/2=RESET_N and 3/4=GND, contrary to the active netlist.
- The existing manufacturing BOM already has the correct J1 supplier mapping. Do not regenerate over it until the exporter preserves all purchasing, ownership, status, and notes fields.

## Public sourcing check — 2026-12-30
- DigiKey Singapore lists Same Sky PJ-202AH at S$1.18 each before VAT (S$1.2862 including VAT), with 33,477 shown in stock and a 17-week manufacturer lead time. Listing: https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450
- Yuzu's current custom-keycap pricing is US$1.10 per 1u below 45u. Twenty 1u keys therefore calculate to US$22 before shipping/tax. Current pricing: https://yuzukeycaps.com/custom-keycaps. The user-specific artwork and installed mechanical clearance are still not approved.
- AMPUL AM4262 product specification confirms 8 V DC, 1 A, 5.5 x 2.1 mm, centre positive. Current delivered Singapore price and loaded regulation/ripple remain unverified: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm

## GitHub source-of-truth check
GitHub main currently resolves to `ff9fd4381bd00e15cc7fb353e932f4be9cedb02f` (commit dated 2026-12-30 09:19:37 UTC). The later commit SHAs cited in earlier chat progress messages were not returned by the current repository commit search. Treat this current branch head as authoritative; do not rely on those earlier claimed commit links.

## Release disposition
FABRICATION HOLD. No BOM, order list, inventory checklist, workbook, active schematic, active PCB, Gerber, enclosure, or release output was changed. Next: reconcile generator metadata and pin mapping in a disposable copy; compare all purchasing columns; independently trial the manufacturer-correct J1 footprint and rerun full-board checks. Resolve VIN_PROTECTED current and component-card coverage before release.

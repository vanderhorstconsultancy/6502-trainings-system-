# Rev P factory preflight — 27 December 2026, 14:14 SGT

## Scope and source identity

Reopened PCBKit project `pvooy7m2oxmlqdp6v` (Single Board Rev P) and used its active root KiCad files. The active sources were not modified.

- `board.kicad_pcb` SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- `board.kicad_sch` SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- `board.kicad_pro` SHA-256: `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`

## Factory preflight (local only; no quote, upload, order or spend)

Ran `pcbkit factory board.kicad_pcb` twice into temporary folders: default assembly mode and with `--through-hole`. No `--quote` was used; no files were sent to JLCPCB.

### Through-hole-inclusive package

- Factory preflight exit: 1 (blocked).
- Gerber ZIP generated: 747,523 bytes; contains 11 copper/mask/paste/silkscreen/outline/drill/job files.
- BOM: 81 grouped rows, 112 total component quantity.
- Placement file: 112 placements, 113 lines including header.
- Factory footprint placement: 43 components auto-oriented/placed using factory footprint data; 69 positions are passed through from board footprints and explicitly require review in the factory preview.
- Four mounting holes H1–H4 are intentionally omitted from the assembly BOM and flagged as board-only items.
- 46 BOM designator groups have no LCSC part number.
- Eight parts have a zero-stock blocker in the factory parts lookup: R3 (C1371014) and DS1–DS8 (C6671987).
- 1 board error blocks release: J1 (PJ-202AH) lead-hole mismatch. The current footprint has 1.60 × 1.00 mm drills where the leads require 3.50 × 1.00 mm and 3.00 × 1.00 mm slots.

### Default package without through-hole placement

The placement file contained only its header. For this THT-heavy design, the through-hole-inclusive preflight is the relevant review artifact. It is not a manufacturing approval.

## Procurement evidence refreshed this run

- DigiKey Singapore listing for Same Sky PJ-202AH: S$1.18 each ex-VAT at quantity 1; S$1.2862 including VAT. Listing says 33,477 in stock and 17-week standard manufacturer lead time. Confirm at checkout; no purchase made. Source: https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450
- AMPUL AM4262: manufacturer/seller page still specifies 8 V DC, 1 A, 5.5 × 2.1 mm, inner positive, 1 m cable. It does not publish adequate output tolerance/ripple data for engineering qualification; Singapore landed price remains unconfirmed. Source: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
- Yuzu custom keycaps: current official pricing is US$1.10 per 1u below 45u, so 20 keys have a US$22 base price before shipping. KAM is listed as a profile; exact artwork and installed clearance remain unapproved. Source: https://yuzukeycaps.com/custom-keycaps

## Release decision

Keep FABRICATION HOLD. Do not substitute J1 without a full land-pattern/copper redesign and DRC. Resolve the eight zero-stock parts and missing LCSC identifiers or designate manual assembly; verify all 69 pass-through placements. Confirm the user-owned Y2 marking/electrical output. Regenerate and reconcile the release BOM, order list, inventory checklist and workbook only after the active schematic/PCB pairing and sourcing choices are agreed. Adapter electrical qualification, keycap artwork/clearance, enclosure material decision, physical fit and thermal tests remain open.

No active PCB, schematic, BOM, workbook, inventory or order file was altered in this preflight.

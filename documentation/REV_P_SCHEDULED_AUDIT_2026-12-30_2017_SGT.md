# Rev P scheduled engineering audit — 30 December 2026, 20:17 SGT

## Current source review

Reopened PCBKit project **6502 Hexadecimal Microcomputer Trainer — Single Board Rev P** (project `pvooy7m2oxmlqdp6v`) and its active root schematic, PCB, DESIGN note, manufacturing BOM and procurement addendum.

Active source SHA-256 values:
- PCB: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- Schematic: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- DESIGN.md: `b67bc7040a719e60c51a8fe53435389ee65537c4bb91e264de3afdbfe216c259`
- manufacturing/BOM.csv: `f8d0e66d0cb0756e3576bbd53c694a72112c502dce67d70d746728b08e410874`
- manufacturing/PROCUREMENT_ADDENDUM.csv: `222b6cf8240b19aab8d43806e0d5c0e0bbde653f87c8124b284fb4855abbb258`

Fresh `pcbkit check board.kicad_sch board.kicad_pcb --json --all` completed successfully but still reports **1 hard PCB error and 0 warnings**. This is not a configured-library KiCad DRC/ERC sign-off. The current project status continues to identify J1's plated-slot geometry as the hard error, 68 component-card proximity/coverage checks unresolved, and VIN_PROTECTED track width only partially assessable because design current is unspecified.

## Generator reconciliation — expanded blocker

The local PCBKit root `scripts/design.py` is not an authoritative representation of the active design. In addition to the previously known stale J1 and SW21 definitions, inspection found stale engineering notes:
- J1 is generated as PJ-102A / 2.0 mm ID jack rather than active Same Sky PJ-202AH.
- SW21 generator pin map is 1/2=RESET_N and 3/4=GND, whereas the active schematic/netlist is 1/3=RESET_N and 2/4=GND.
- Generator power note still describes a 9–12 V barrel input and recommends 9 V; current active design baseline and bring-up notes specify an 8.0 V current-limited source.
- Generator reset note repeats the obsolete SW21 pin grouping.
- `scripts/export_bom.py` writes directly to `manufacturing/BOM.csv`, but its grouped output schema does not preserve the current purchasing workbook/BOM ownership, supplier-status and decision metadata.

The repository's `scripts/export_bom.py` path is absent on GitHub main (404); the script inspected above is in the PCBKit project folder. Therefore the earlier claim that the generator corrections were validated in isolation is not sufficient evidence of a safe integrated generator release. No generator was run and no active source or purchasing record was changed in this run.

## Procurement refresh

- **J1:** Same Sky datasheet revision 1.05 dated 24 July 2025 still exposes a manufacturer recommended PCB layout and links to 3D model/PCB footprint resources. DigiKey Singapore currently shows exact PJ-202AH, S$1.18 ex-GST / S$1.2862 with displayed GST at quantity 1, 33,040 stock, 17-week standard manufacturer lead time. JLCPCB lists exact MPN PJ-202AH as C7435395 at US$1.3060 quantity 1 and says its parts-library stock is for PCBA only, not separately shipped. Mechanical footprint remains unqualified; do not alter the active board by guessing slot geometry.
- **Adapter:** AMPUL AM4262 page currently lists €5.86 ex-VAT and in-stock status; 8 V DC, 1 A, 5.5 × 2.1 mm, centre-positive, 1 m cable. It is dimensionally/polarity compatible on paper, but ripple, loaded regulation, safety evidence and Singapore landed cost remain unqualified. Continue current-limited 8.0 V bench-supply bring-up.
- **Keycaps:** Yuzu's live custom page currently states US$1.10/u for sets below 45u, so 20 × 1u legends indicate US$22 base. The page now says no minimums on its main landing page; the earlier 10-key minimum is not relied upon. Profile/artwork photo proof, installed MX-stem/plate/case clearance and Singapore checkout/import charges remain open.

## Enclosure and release

Separate enclosure project remains PETG, with dated output manifest and 28/28 CAD checks, but its U10 model hotspot remains 91.8°C at 50°C ambient versus the stated PETG 70°C softening reference. Do not print. Physical fit and thermal measurements remain outstanding. The active PCB, schematic, BOM, procurement addendum, workbook, Gerbers and enclosure geometry were not modified.

**Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.** Next work: compare the official manufacturer CAD/footprint against J1 on a temporary board; reconcile the complete generator (including power/reset notes) against the active schematic and purchasing metadata in an isolated copy; only then consider regenerating records. No purchases, payments, factory submissions or print jobs were made.

## Public references checked 30 December 2026

- [Same Sky PJ-202AH datasheet](https://www.sameskydevices.com/product/resource/pj-202ah.pdf)
- [DigiKey Singapore PJ-202AH](https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450)
- [JLCPCB PJ-202AH / C7435395](https://jlcpcb.com/partdetail/CUI-PJ202AH/C7435395)
- [AMPUL AM4262](https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm)
- [Yuzu custom keycaps and current pricing](https://yuzukeycaps.com/custom-keycaps)

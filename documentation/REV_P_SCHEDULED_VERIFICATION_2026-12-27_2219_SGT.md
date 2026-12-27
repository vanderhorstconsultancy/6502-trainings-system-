# Rev P scheduled verification — 27 December 2026, 22:19 SGT

## Starting state reviewed

- Repository: `vanderhorstconsultancy/6502-trainings-system-`, branch `main`.
- Starting GitHub head independently read from the branch endpoint: `0e04505c983a2b3069700c85bd0b6711d45618d1`.
- Active electrical PCBKit project: `pvooy7m2oxmlqdp6v`; saved goal/waiting status read.
- Separate enclosure project: `pd3g6keqbojt7i36j`; saved status and current output manifest/report read.
- No active PCB, schematic, BOM, workbook or manufacturing output was modified.

## Fresh active-source verification

SHA-256 values recomputed in the active PCBKit project:

- `board.kicad_pcb`: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- `DESIGN.md`: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`

Fresh `pcbkit check board.kicad_pcb board.kicad_sch --json --all`:

- PCB: one error, zero warnings. The sole error is J1 PJ-202AH lead/hole mismatch.
- Schematic electrical check: zero errors, zero warnings.
- 68 parts-set/MPN coverage notices remain; these are not 68 PCB DRC errors.

## J1 measurement and routing evidence

KiCad `pcbnew` inspection of the active board confirms:

- J1 footprint: `BarrelJack_Pin2mm_PJ-202AH`, origin (225.000, 175.000) mm, rotation 180°.
- Pad 1 VIN_RAW: centre (225.000,175.000), copper 2.6 × 2.0 mm, drill 1.6 × 1.0 mm.
- Pad 2 GND: centre (219.000,175.000), copper 2.6 × 2.0 mm, drill 1.6 × 1.0 mm.
- Pad 3 NC: centre (222.000,179.700), copper 2.0 × 2.6 mm, drill 1.0 × 1.6 mm.
- Existing B.Cu VIN_RAW route: segment from (225.000,175.000) to (222.801,177.199) mm, width 0.8 mm; it continues horizontally from (222.801,177.199) to (201.000,177.199) mm.
- Existing F.Cu GND route leaves pad 2 from (219.000,175.000) to (219.000,166.000) mm, width 0.5 mm.

This makes the local routing geometry explicit, but no safe reroute has been tested or promoted. The previous reference-footprint substitution remains scratch-only because it caused hard copper/mask/hole DRC findings. Do not enlarge holes or adopt a replacement footprint without complete slot, annular-ring, copper, mask, zone and physical fit checks.

## Current manufacturer and sourcing lookup

- Same Sky official PJ-202AH datasheet revision 1.05 (dated 24 July 2025) confirms 2.0 mm centre pin, 5.0 A rating, right-angle THT, and the recommended PCB layout: https://www.sameskydevices.com/product/resource/pj-202ah.pdf
- DigiKey Singapore listing for exact PJ-202AH (CP-202AH-ND) displays S$1.18 each at qty 1, S$1.001 each at qty 10, and a 17-week standard manufacturer lead time. Its stock/pricing page is a snapshot and must be rechecked at checkout: https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450
- AMPUL AM4262 product page currently displays €5.86 excl. VAT and in-stock status for 8 V DC, 1 A, 5.5 × 2.1 mm, centre-positive, 1 m cable, IP22. This confirms nominal interface specifications only; output tolerance, ripple/noise, safety certification suitable for Singapore use, and Singapore landed price are not established: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
- Yuzu FAQ confirms fully custom sets can be created from 10 keys, standard MX cross-mount compatibility, and KAM as a uniform-height profile; custom sets are photographed for approval before dispatch. Current homepage advertises about US$64 for a standard 65% custom set, but no exact quote for this 20-key keypad was found. The prior US$22 estimate is not a current verified exact-order quote: https://yuzukeycaps.com/faq ; https://yuzukeycaps.com/

## Enclosure recheck

The current PETG enclosure project output directory `enclosure/out_active_20261227` contains base/top STEP and GLB outputs, insert/heatsink-envelope GLBs, manifest and report. The manifest specifies PETG and a 70 °C softening limit. The report is `ok: true`, with 28 checks and no failed findings. It checks geometry/clearance only; physical print, fit, insert installation, keycap fit and thermal tests remain open. Earlier modelled U10 hotspot of 91.8 °C at 50 °C ambient remains a serious thermal warning relative to the stated PETG limit. Do not print the PETG case as qualified.

## Procurement/release record disposition

The active project contains a BOM, procurement addendum and placement records. The GitHub purchasing workbook exists, but this run did not decode or reconcile it against every BOM/order/inventory copy. The stale KiCad source archive and review of the 69 factory placements remain open. Existing external distributor sourcing for R3 and DS1–DS8 must be retained separately from factory-library zero-stock flags; no substitutions are authorised. Y2 is still a user-owned part whose actual marking/output must be verified.

## Disposition

**ENGINEERING CANDIDATE — FABRICATION HOLD.** No active design or purchasing data was changed. No Gerber release, purchase, payment, supplier contact, factory quote/upload, manufacturing submission or printing occurred.

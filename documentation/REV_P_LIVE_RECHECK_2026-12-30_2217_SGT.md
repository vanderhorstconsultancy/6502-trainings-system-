# Rev P live recheck — 30 December 2026, 22:17 SGT

## Scope and source state

Reviewed PCBKit project `pvooy7m2oxmlqdp6v` (Single Board Rev P), enclosure project `pd3g6keqbojt7i36j`, and repository `vanderhorstconsultancy/6502-trainings-system-` on `main`.

The latest repository commit found before this report is `15b36b8d080a22cbd2474c1cbb6ef64b3d8897ca` (J1 footprint recheck). No board, schematic, BOM, order list, inventory file, or workbook was modified in this run.

## Corrected J1 footprint finding

A local footprint file DOES exist:

`parts.pretty/BarrelJack_Pin2mm_PJ-202AH.kicad_mod`

This corrects the previous status note saying the recommended local footprint was absent. The file's present pad drills are:
- Pad 1: oval 1.6 × 1.0 mm
- Pad 2: oval 1.6 × 1.0 mm
- Pad 3: oval 1.0 × 1.6 mm

The PCBKit part-model check continues to flag the J1 lead-slot geometry (modelled requirements previously reported as 3.5 × 1.0 mm, 3.0 × 1.0 mm, and 3.0 × 1.0 mm). Do not simply enlarge slots: first qualify copper annuli, mask, clearances, drill manufacturability and the exact manufacturer drawing/terminal orientation.

The Same Sky PJ-202AH datasheet rev 1.05 dated 2025-07-24 identifies a 5 A, 24 V, right-angle through-hole connector with 2.0 mm centre pin. Its recommended PCB layout is on page 2. Manufacturer source: https://www.sameskydevices.com/product/resource/pj-202ah.pdf

## Fresh KiCad and netlist checks

Native KiCad CLI results against the active root files:
- PCB DRC report: 22 violations, all reported as local footprint-library configuration warnings; 0 unconnected pads; 0 footprint errors.
- Schematic ERC: 0 errors and 23 warnings.
- These KiCad results do not clear the separate PCBKit part-model J1 slot finding.

Exported schematic netlist confirms:
- J1 pin 1 = VIN_RAW
- J1 pin 2 = GND
- J1 pin 3 = unconnected
- SW21 pins 1 and 3 = RESET_N
- SW21 pins 2 and 4 = GND

## Current public sourcing check

- Same Sky PJ-202AH: DigiKey Singapore listing shows S$1.18 each excluding VAT (S$1.2862 including VAT), and 17-week manufacturer lead time; stock is shown but is time-sensitive. https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450
- JLCPCB C7435395 is listed as PJ-202AH at US$1.306 for quantity one; JLCPCB states parts are held for PCBA and cannot be shipped separately. https://jlcpcb.com/partdetail/CUI-PJ202AH/C7435395
- AMPUL AM4262 adapter listing: €5.86 excluding VAT, in stock; 8 V DC, 1 A, 5.5 × 2.1 mm, centre-positive, 1 m lead. This matches nominal connector/polarity requirements, but loaded regulation, ripple, temperature and Singapore delivered cost are not yet qualified. https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
- Yuzu custom keycaps: current official pricing is US$1.10 per 1U for orders under 45U. A 20-key custom KAM set therefore has a base estimate of US$22. Yuzu's shipping page says US$15 to most countries, but exact Singapore checkout shipping/tax should be confirmed before treating US$37 as a landed total. Made-to-order custom sets have photo approval before dispatch. https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/guides/orders/shipping

## Enclosure and release

The enclosure project status still records STEP/GLB/STL/3MF outputs and 28/28 CAD checks, with base dimensions 245.8 × 205.8 × 14.1 mm and top dimensions 249.4 × 209.4 × 40.0 mm. The U10 modelled hotspot remains 91.8 °C at 50 °C ambient against a stated PETG 70 °C softening reference. Physical fit and thermal tests, and PETG-versus-ASA selection, remain open. Do not print the enclosure yet.

## Release disposition

ENGINEERING CANDIDATE — FABRICATION HOLD.

Next task: correct the existing local PJ-202AH footprint slot geometry in an isolated copy, run PCBKit and KiCad DRC, and inspect copper/mask clearances before any active-board change. Then reconcile the BOM generator with the active schematic while preserving purchasing metadata. Adapter and keycap choices remain technically plausible candidates, not approved purchase items.

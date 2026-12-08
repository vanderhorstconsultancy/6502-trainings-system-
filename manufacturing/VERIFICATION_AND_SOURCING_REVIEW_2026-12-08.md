# Rev P verification and sourcing review — 8 December 2026

## Active source reviewed
PCBKit project: `pvooy7m2oxmlqdp6v` — 6502 Hexadecimal Microcomputer Trainer, Single Board Rev P.
Active source files: root `board.kicad_sch` and `board.kicad_pcb`. GitHub purchasing files were checked against the active project; C29 is 2.2 nF in the detailed BOM and the prior schematic correction is retained.

## KiCad checks (8 Dec 2026)
- Schematic ERC: **0 errors, 23 warnings**. All 23 are local footprint-library-link warnings because the project-local `parts` library is not enabled in this CLI configuration; no electrical ERC errors were reported.
- PCB DRC: **0 unconnected pads, 0 footprint errors**. The 22 reported items are all local footprint-library configuration warnings for the custom `parts` library; no copper/clearance/outline errors are listed.
- The 22 DRC warnings and 23 ERC warnings are configuration warnings, not evidence that the board has passed physical validation. The project should be opened with its included `fp-lib-table`/local libraries for a clean workstation-side recheck.

## Enclosure
The latest `enclosure/out/report.json` has `ok: true`; every reported check is marked true. It confirms closed printable solids, both shells fit a 256 x 256 mm bed, display windows and ZIF access are clear, and the 1U keycap envelope has 1 mm clearance. It is still a CAD clearance check, not a fit test with purchased parts. Measure the actual display and heatsink stack before final printing.

## Power input compatibility — important sourcing hold
The PCB uses CUI/Same Sky **PJ-102A**, a 5.5 mm outer / **2.0 mm inner** jack (LCSC C20518877). Datasheet/product data identify a 2.00 mm centre pin. Many readily found Singapore 9 V adapters use a 5.5 x 2.1 mm plug, while others use 5.5 x 2.5 mm; neither should be assumed to mate correctly with this 2.0 mm jack. The currently found 9 V 1 A RS stock listing (RS 762-701) is 5.5 x 2.1 mm and therefore is **not approved as a compatible pick**. Keep the adapter as unselected until a 5.5 x 2.0 mm centre-positive plug is confirmed, or deliberately change the jack/footprint and recheck the case/PCB. Preferred electrical range remains regulated 8 V, with 9 V fallback only if plug fit and loaded voltage are verified. Do not use 12 V as the default.

## Keypad sourcing
The current 20 x CHERRY MX2A-11NW selection is still provisional. It is a linear MX-style switch; confirm its 5-pin PCB mount against the actual switch footprint and desired feel before purchase. The 20 keycaps need standard MX cross stems and 1U size. A generic 104/108-key set is not guaranteed to contain the unusual legends (RESET, GO, STEP, EXAM); either source blank 1U caps and apply durable legends, or order a custom legend set. No exact keycap SKU is approved yet.

## Remaining purchasing line
R11 is still the only fitted BOM reference without an exact manufacturer part number: 10 kΩ, axial DIN0207, 10.16 mm pitch. Select a 1% THT part with compatible lead spacing/body length, then propagate it through all BOMs and workbook.

## Prototype risk / disposition
- MAX7219 U6 5 V PDN model remains above the target impedance at high frequency; measure 5 V ripple under full display load.
- Verify 7805 headroom after the series Schottky diode with the selected adapter; measure regulator temperature/current.
- Verify CPU 1 MHz direct clock, ACIA clock, UART, reset, keypad, displays and EEPROM page write/readback on the first assembled board.
- Confirm physical heatsink mounting/insulation and display height before printing the final case.
- JLCPCB package is bare-board fabrication only; many parts are not available for turnkey assembly.
- **Disposition: first-prototype candidate only; not production-ready. No orders placed.**

## External reference links
- PJ-102A manufacturer data: https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/PJ-102A/275425
- PJ-102A LCSC listing: https://www.lcsc.com/product-detail/C20518877.html
- RS Singapore adapter catalogue: https://sg.rs-online.com/web/c/power-supplies-transformers/power-supplies/ac-dc-adapters/
- Singapore keyboard specialist (custom keycap enquiries): https://qwertyqop.com/pages/store-locator

# Rev P scheduled native and factory audit — 24 December 2026, 04:11 SGT

## Sources and baseline
- GitHub repository: `vanderhorstconsultancy/6502-trainings-system-`, branch `main`.
- Actual branch HEAD read before changes: `d6558d964c9d087233da448483e1a568529480c8` (commit message: `docs: append 03:12 Rev P verification correction`).
- Authoritative PCBKit project: `pvooy7m2oxmlqdp6v`, “6502 Hexadecimal Microcomputer Trainer — Single Board Rev P”.
- Separate enclosure project: `pd3g6keqbojt7i36j`.
- Current PCBKit root hashes: schematic SHA-256 `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`; PCB SHA-256 `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`.
- The repository’s previous release status and earlier reports contain historical hashes and some inconsistent BOM/placement summaries. This audit records a new, directly observed local run; older figures are not silently treated as current.

## Fresh checks performed
- `pcbkit check board.kicad_sch board.kicad_pcb --json --all`: **0 errors, 4 warnings**. All four are board-only mechanical mounting footprints H1–H4, each intentionally absent from the electrical schematic. The schematic check has no semantic errors. It separately reports many MPNs not present in PCBKit’s local parts set; this is a parts-library qualification gap, not an ERC error.
- KiCad CLI version: **10.0.9**.
- `kicad-cli pcb drc board.kicad_pcb`: **22 violations, 0 unconnected pads, 0 footprint errors**. Inspection of the report shows the 22 findings are local custom `parts` footprint-library configuration warnings (“library not enabled in current configuration”). This is not a clean, portable workstation DRC sign-off.
- `kicad-cli sch erc board.kicad_sch`: **23 warnings, 0 errors**. The warnings are custom `parts` footprint-library lookup/link configuration warnings in this sandbox.
- Board project settings contain a global minimum clearance of **0.25 mm**, and all eight configured net classes show **0.25 mm** clearance. This is a settings check; it does not replace review of the factory’s interpreted files.
- SW21 remains the four-pad external reset landing footprint. The project’s recorded mapping is pads 1+3 = RESET_N and pads 2+4 = GND. No electrical source was changed.

## New local factory-package run (no external upload or quote)
Ran `pcbkit factory board.kicad_pcb -o /tmp/revpaudit/factory --through-hole --json`. No `--quote` was used and no files were sent to JLCPCB.
- Board: 2 layers, 1.6 mm.
- Generated 10 Gerber layers/files plus PTH and NPTH drill files and a Gerber job file; the ZIP was generated locally and held against the board.
- BOM: **112 references in 81 groups**.
- Placement file: **116 entries**. The tool identifies **42** entries oriented using factory-footprint mapping and **74** entries needing visual review in a factory preview.
- Factory package is **blocked** because H1, H2, H3 and H4 are on the PCB but absent from the schematic-derived BOM.
- Forty-seven reference positions are listed without a factory/LCSC number, so JLCPCB cannot fit those items from this package. They include through-hole capacitors, TVS, PTC, all 20 keypad switches, several ICs and oscillators. The package is therefore not turnkey assembly-ready.
- The tool reports **0 stock** for R3 (LCSC C1371014) and DS1–DS8 (LCSC C6671987) in its current parts availability check. These are supplier/assembly availability observations, not proof that the MPNs are globally unavailable. Do not substitute without electrical, mechanical, pinout and footprint qualification.
- SW21 is singled out as a part whose placement orientation/pin-1 direction is not known from the current factory mapping and must be checked in a factory preview.
- Gerber ZIP, BOM and placement files were generated only under the temporary audit folder; they were not copied into the release folder and are not approved manufacturing outputs.

## Public sourcing refresh
- The exact display remains Kingbright SC56-11EWA. The latest public Element14 listing previously checked is not re-quoted in this run; the fresh factory parts check still reports its LCSC mapping at zero stock. Keep the existing MPN pending live distributor stock and price confirmation at purchase time.
- Adapter search again found no exact 8 V DC, at least 1 A, centre-positive, 5.5 × 2.00 mm plug match. The newly surfaced 8 V / 1 A Jex supply is out of stock and has a 5.5 × 2.1 mm plug; AMPUL’s 8 V / 1 A supply is also 5.5 × 2.1 mm. Neither is approved for the PJ-102A 5.5 × 2.00 mm jack. Continue current-limited 8.0 V bench-supply bring-up; do not force a 2.1 mm plug into the 2.0 mm jack.
- Yuzu’s current custom-keycap page confirms US$1.10 per 1U below 45U, so 20 custom 1U caps have a US$22 base price. Its current shipping page says US$15 to most destinations, with Singapore usually under a week after dispatch; exact destination pricing is determined by country/checkout and import fees may apply. Custom sets are made to order, take up to 9 working days to produce, and receive a photo preview for approval before shipment. KAM remains a preferred profile candidate, not an approved final design: exact legends, stem compatibility and installed roof/adjacent-key clearance still require proof and physical check.

## Enclosure and release implications
- The previous recorded enclosure PCB hash `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f` differs from the current active PCB hash `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`. The historical enclosure geometry report and STEP/STL files must not be treated as validation against this current board. The prior case-project environment report said OCP/CadQuery were absent; this run did not rebuild the case.
- Do not modify BOM quantities, supplier order lists, inventory ownership, workbook or release manufacturing files based solely on unqualified substitutions or a blocked local factory package.
- Next gates: resolve H1–H4 mechanical-only BOM representation; make the custom KiCad symbol/footprint libraries portable and rerun DRC/ERC in a clean project configuration; visually review all 74 placement rows and SW21 orientation; resolve zero-stock factory parts or document hand-soldering; rebase/rebuild enclosure against the active PCB; qualify the exact adapter; approve keycap artwork and physical fit; reconcile all purchasing artefacts only after those checks.

**Disposition: HOLD — first-prototype engineering candidate only; not approved for fabrication or production.** No orders, payments, supplier quote uploads, fabrication submissions or paid print jobs were made.

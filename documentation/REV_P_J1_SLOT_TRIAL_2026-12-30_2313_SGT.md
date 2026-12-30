# Rev P J1 slot trial and live-source recheck — 30 December 2026, 23:13 SGT

## Source state reviewed first
- Repository: vanderhorstconsultancy/6502-trainings-system-, branch main; README and the latest J1 live-recheck report were fetched before work.
- Authoritative PCBKit project: pvooy7m2oxmlqdp6v (Single Board Rev P). Enclosure project: pd3g6keqbojt7i36j.
- Active PCB SHA-256: b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1.
- Active schematic SHA-256: bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8.
- DESIGN.md SHA-256 in PCBKit: b67bc7040a719e60c51a8fe53435389ee65537c4bb91e264de3afdbfe216c259.
- The active PCB and schematic hashes did not change during this run.

## Fresh native checks
- PCBKit check of board.kicad_sch and board.kicad_pcb: PCB 1 error, 0 warnings; schematic 0 errors, 0 warnings.
- The single PCB error is J1 footprint_holes: the PJ-202AH part card says the current 1.60 x 1.00 mm / 1.00 x 1.60 mm drills are too small for its three kinked leads. PCBKit recommends its canonical footprint name pcbkit:BarrelJack_CUI_PJ-202AH_Horizontal.
- DRC coverage: 41/41 checks evaluated. Current-dependent VIN_PROTECTED track-width check remains partial because current is unspecified; 68 parts-card proximity/MPN coverage checks remain partial. These are coverage gaps, not 68 additional DRC errors.
- KiCad 10.0.9 CLI on the active board: 22 local footprint-library configuration warnings, 0 unconnected pads, 0 footprint errors. ERC: 0 electrical errors and 23 local footprint-library warnings. Not a clean target-workstation library sign-off.

## Isolated J1 slot trial
A temporary copy of the active board, schematic, project configuration and local parts library was created under the sandbox temporary directory. Only the temporary J1 drill definitions were altered to the part-card dimensions (terminal 1: 1.0 x 3.5 mm local; terminals 2 and 3: 1.0 x 3.0 mm local; pad rotation preserved). No active file was edited.

The trial is NOT qualified:
- PCBKit trial check reported 97 errors and 1 warning.
- 5 errors are J1 hole-clearance findings: current copper/zone geometry leaves 0.00 mm clearance for four interactions and 0.0505 mm for one, against the 0.25 mm project requirement.
- 1 additional warning is J1 silkscreen clipped by the pad-2 solder-mask region.
- 92 drill_out_of_range findings are also reported in the copied board under the current board drill constraints; they require baseline comparison before attribution to the J1 change. The temporary KiCad CLI report still shows the environment's local footprint-library warnings and zero unconnected pads/footprint errors; it is not a clean fabrication sign-off.
- The trial therefore demonstrates that simply enlarging slots is unsafe. Copper/zone clearances and mask/silkscreen need a coordinated redesign and rerun. Do not copy this trial into the active board.

## Generator and purchasing records
The live scripts/design.py remains stale:
- J1 still names PJ-102A and its old footprint/BOM mapping.
- SW21 still maps pins 1/2 to RESET_N and 3/4 to GND in the generator, while the active schematic netlist confirms pins 1/3 RESET_N and 2/4 GND.
- The generator notes retain obsolete power-input and reset-switch descriptions.
Do not run scripts/export_bom.py against the canonical purchasing BOM: it overwrites supplier/ownership/status metadata. No BOM, order list, inventory checklist, workbook, placement file or Gerber was changed.

## Current sourcing references checked this run
- Same Sky PJ-202AH datasheet rev 1.05 dated 24 July 2025, page 2: manufacturer recommended PCB layout and linked CAD resources. Keep exact official CAD/physical sample qualification open.
- JLCPCB identifies PJ-202AH as C7435395; listing says its parts are held for PCBA and cannot be shipped separately.
- AMPUL AM4262 remains a dimensional/polarity candidate only; loaded regulation/ripple, safety evidence and Singapore delivered cost remain unqualified.
- Yuzu 20-key custom 1U KAM remains a quote/proof candidate; exact Singapore checkout, artwork approval, MX stem/plate and case clearance remain open.

## Enclosure and release
The enclosure project status remains 28/28 CAD checks for its saved PETG outputs, base 245.8 x 205.8 x 14.1 mm and top 249.4 x 209.4 x 40.0 mm. Its modelled U10 hotspot remains 91.8 C at 50 C ambient versus a stated PETG 70 C softening reference. Do not print; physical fit/thermal test and PETG-versus-ASA decision remain open.

Disposition: **ENGINEERING CANDIDATE — FABRICATION HOLD**.

No active schematic, PCB, BOM, workbook, order records, Gerbers or enclosure geometry changed. No orders, payments, factory submissions or print jobs were made.

# Rev P scheduled verification — 26 December 2026, 21:11 SGT

## Disposition

**HOLD — first-prototype engineering candidate only. Not approved for fabrication, assembly or production.** No orders, payments, factory uploads, quotes or print jobs were made.

This audit starts from GitHub `main` at `2eef05ea96c413fd3a3c0caeb9bcb975fa122d6b` and the live PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v`.

## Active source and electrical checks

SHA-256 of the live PCBKit root files:
- `board.kicad_pcb`: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- `board.kicad_sch`: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- `board.kicad_pro`: `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`

Fresh checks on those exact root files:
- PCBKit native check: schematic 0 errors / 0 warnings; PCB 0 errors / 4 warnings. All four warnings are board-only H1–H4 mounting-hole footprints. The schematic also has 68 `not_in_the_set` notices: existing MPN/LCSC-bearing component records that are not represented in PCBKit's local electrical parts set. These are not 68 missing BOM MPNs. Y2 is a separate user-owned 1 MHz oscillator whose exact MPN is not recorded.
- Schematic/PCB parity script: 112 schematic components, 116 PCB footprints (the four extra footprints are H1–H4), 542 connected pins, 34 explicit NC pins, 610 PCB pads, zero shared-pad net mismatches.
- Address decoder test: PASS for all 65,536 addresses (32,768 SRAM, 32,750 ROM, 16 VIA, 2 ACIA).
- KiCad CLI: 0 unconnected pads, 0 footprint errors, 0 electrical ERC errors. Its 22 DRC and 23 ERC messages are custom `parts` library lookup/link warnings because this standalone invocation did not load the project's local library table; use the PCBKit native check as the authoritative project-aware result.

## Manufacturing dry run (local only)

Ran `pcbkit factory board.kicad_pcb --out /tmp/revp_factory_check --json` without `--quote`. It generated a temporary two-layer, 1.6 mm package containing the 12 Gerber/drill/job outputs, a 112-reference BOM (81 grouped kinds), and a placement file.

The package is **held**, not released:
- PCBKit reports H1, H2, H3 and H4 are on the board but absent from the BOM.
- Zero components were recognized for factory placement; all 116 through-hole footprints remain hand-solder items in this package.
- Many components have no JLCPCB factory number, and the report identifies R3 (C1371014) and the eight SC56-11EWA displays (C6671987) as zero-stock at the checked factory snapshot.
- No JLCPCB preview, quote or upload was requested. Temporary outputs are not an order pack.

Current active procurement files in this PCBKit project: BOM.csv 112 data rows; BOM_missing_MPN.csv header-only; PROCUREMENT_ADDENDUM.csv 5 data rows; PICKPLACE_ALL_FRONT.csv 109 data rows; PICKPLACE_SMD_FRONT.csv 0 data rows. Multiple old workbook copies exist under archived/old-disk folders; there is no verified current canonical workbook in the active root. These files must not be described as reconciled.

## J1 mechanical qualification correction

The live design uses Same Sky PJ-202AH / JLCPCB C7435395. Local footprint file: `parts.pretty/BarrelJack_Pin2mm_PJ-202AH.kicad_mod`. Its terminal orientation has previously been compared to the manufacturer drawing, but the manufacturer-native CAD has not been retrieved and overlaid. The text-extracted datasheet gives the recommended terminal layout and mating plug class (5.5 mm OD / 2.1 mm ID; 2.0 mm actual centre pin), but does not provide enough native hole geometry in the text extraction to certify the local oval drill sizes. Therefore earlier categorical claims that the footprint is definitively wrong by a specific slot size are not fully substantiated. **Mechanical fit remains unqualified** until the official CAD or a physical sample is measured against a controlled footprint revision. Do not guess new drill dimensions.

DigiKey Singapore's current page lists PJ-202AH at S$1.18 ex-VAT (S$1.2862 incl. VAT), with 33,547 listed in stock and a 17-week manufacturer lead time. This is a public snapshot, not reserved stock.

## Adapter and keycaps

- AMPUL AM4262 public listing: €5.86 ex-VAT, 8 V DC / 1 A, 5.5 × 2.1 mm plug, centre-positive, 100–240 V AC input. Shipping is shown from €9.06 for the selected destination; Singapore checkout cost has not been verified. Regulation/ripple under load and safety evidence for the intended use remain unqualified. Use the current-limited 8.0 V bench supply for first bring-up.
- Yuzu custom keycaps: current published tier is US$1.10 per 1U below 45u; 20 keys = US$22 base. Shipping is US$15 to most destinations, with country-specific checkout pricing; the current guide says most parcels arrive 4–18 days after dispatch and Singapore is usually under a week. Production takes up to 9 working days and custom sets receive photo approval. KAM remains the preferred profile candidate, but final legend proof, stem compatibility and enclosure clearance are not approved. Import charges may apply.

## Enclosure and source synchronization

The separate case project remains based on PCB snapshots that differ from the live PCB. Its old geometry reports do not qualify the active board. The current environment has not produced a fresh enclosure rebuild against the live board; existing STEP/STL/3MF files must not be printed. Rebuild and re-run fit, clearance, heatsink and thermal checks against the exact live PCB before releasing case files.

GitHub `main` remains behind the live PCBKit source for the KiCad archive/manufacturing source. The latest GitHub commit is documentation-only and does not synchronize the live `board.kicad_pcb` and `board.kicad_sch` hashes above. Do not treat the GitHub source archive or its older release-status figures as the active hardware source until it is refreshed and compared byte-for-byte.

## Next gates

1. Resolve the 68 PCBKit local-parts-set records against the existing exact MPNs and factory availability; preserve the user-owned CPU, SRAM, EEPROM, VIA, ACIA and oscillators.
2. Obtain Same Sky's official CAD or measure a physical PJ-202AH sample; only then qualify J1's plated-hole geometry and body clearance.
3. Rebuild and validate the enclosure from the exact active PCB.
4. Reconcile one canonical BOM, non-Mouser supplier list, inventory checklist and workbook; make all quantities and ownership statuses agree.
5. Resolve factory BOM representation of H1–H4 and the PTH/manual assembly strategy; inspect factory previews before any submission.
6. Qualify adapter output regulation/ripple and keycap proof/fit.
7. Complete first-article current, 5 V ripple, regulator/heatsink temperature, 1 MHz CPU clock, 460.8 kHz ACIA clock, UART levels, keypad, display and EEPROM timing/readback tests.

No electrical source, BOM quantity or purchasing commitment was changed in this run.


## J1 library-reference comparison (additional check, 26 December 2026)

A further read-only comparison of `pcbkit parts show pj_202ah --footprint` found a curated PCBKit reference footprint for the same PJ-202AH / LCSC C7435395. Its pad centres, after a 270° rotation and translation to the live J1 origin, match the active board's three terminal centres and numbering. Its reference drills are elongated: pad 1 = 3.5 × 1.0 mm, pad 2 = 3.0 × 1.0 mm, pad 3 = 1.0 × 3.0 mm. The live local footprint instead uses 1.6 × 1.0 mm, 1.6 × 1.0 mm and 1.0 × 1.6 mm drills respectively. The curated reference therefore provides a concrete candidate geometry and confirms the pin-centre pattern, but it is not a retrieved manufacturer-native CAD file (its part card cites a 2019 CUI datasheet source). No footprint was substituted and no board file was changed. Confirm the larger plated slots against the current Same Sky drawing/native CAD or a physical sample before adopting them.

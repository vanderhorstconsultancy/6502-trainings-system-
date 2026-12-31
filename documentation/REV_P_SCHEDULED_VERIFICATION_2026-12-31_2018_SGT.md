# Rev P scheduled verification — 31 December 2026, 20:18 SGT

## Work performed
Reopened the GitHub `main` history, all three PCBKit Rev P projects and the active electrical project files. The latest GitHub main commit observed at the start was `9864ca6bd552ce6378520d30b47bacdf79c9cb9f`.

The active electrical PCB and schematic remain:
- PCB SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- Schematic SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`

## Fresh native check
Ran `pcbkit check board.kicad_sch board.kicad_pcb --json --all` in the active Single Board Rev P project:
- PCB: 1 error, 0 warnings. The sole error is J1 PJ-202AH: the current 1.60 × 1.00 mm holes do not accept the part-card lead envelopes (3.50 × 1.00 mm for lead 1; 3.00 × 1.00 mm for leads 2 and 3). Native checker recommends `pcbkit:BarrelJack_CUI_PJ-202AH_Horizontal`; this is not automatically approved as a drop-in replacement. Verify pad numbering/net mapping, slot geometry, annular rings, copper/mask/edge and enclosure clearances in an isolated board copy before changing the active board.
- Schematic: 0 errors, 0 warnings.
- DRC coverage: 41/41. VIN_PROTECTED current-dependent track-width coverage remains partial because the design current is unspecified.
- Component-card/pinout coverage remains incomplete (68 gaps).

## Design-note correction
The active `DESIGN.md` had a contradictory older sentence saying 9 V was an acceptable fallback, while its current first-power procedure and power summary specify regulated 8.0 V and explicitly reject 9 V. Corrected that single sentence to state that regulated 8.0 V is the bring-up/preferred output and 9 V is not approved. No schematic, PCB, BOM quantity, order list, inventory row, workbook or manufacturing geometry was changed.

Updated active PCBKit DESIGN.md SHA-256: `845e8e9e8bb83a7250b85af6fc3b9cb6fdac9ec04eb31536fe8ba8778fe399e2`.

## Current public sourcing recheck
- Same Sky PJ-202AH datasheet dated 24 July 2025 continues to identify a 2.0 mm centre pin and a 5.5 mm OD / 2.1 mm ID mating-plug class. SnapMagic currently exposes a CAD download lead, but the retrieved page does not provide a verifiable manufacturer-authored drill/slot drawing for this board. Keep J1 on hold. DigiKey Singapore listing identifies CP-202AH-ND and a 17-week standard lead time; live price/stock is not treated as a quote.
- AMPUL AM4262 official page still specifies 8 V DC, 1 A, centre-positive and 5.5 × 2.1 mm. Its nominal connector/voltage matches the active PJ-202AH class, but loaded regulation/ripple, safety/compliance evidence and Singapore landed cost remain unqualified. Bench supply remains first-power source.
- Yuzu current official custom pricing is US$1.10 per 1U below 45U; 20 individual 1U caps calculate to US$22 base. FAQ says custom sets start at 10 keys; KAM sets are made to order and ship within 9 working days. Exact 20-legend photo proof, final Singapore checkout/shipping/import total and physical stem/plate/case fit remain open.

## Enclosure and release
The prior enclosure project status remains: dated PETG output matches active PCB and enclosure-program hashes, with 28/28 CAD checks; U10 thermal model and physical fit/thermal validation remain unresolved. Do not print. The 9 V/8 V note correction is now consistent in the active electrical DESIGN.md; separate enclosure documentation still requires reconciliation.

**ENGINEERING CANDIDATE — FABRICATION HOLD.**

No orders, payments, supplier communications, factory uploads, manufacturing submissions or print jobs. No BOM or purchasing quantities were changed.

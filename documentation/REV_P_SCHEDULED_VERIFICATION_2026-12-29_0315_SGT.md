# Rev P scheduled verification — 29 December 2026, 03:15 SGT

## Scope and starting state
Reopened PCBKit electrical project `pvooy7m2oxmlqdp6v` and enclosure project `pd3g6keqbojt7i36j`; read both saved status records. GitHub `main` starting head: `8a94542661ba61fbc85398431bbee35dc2648e49`.

## Active electrical source
Live electrical root unchanged:
- PCB SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`
- Schematic SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- DESIGN.md SHA-256: `b677a7334068ff9997dbfb5cfcf7edcb28415aae65fd669aca5ee5d7657bf580`

Fresh `pcbkit check board.kicad_pcb board.kicad_sch`: PCB 1 hard error, 0 warnings; sole error is J1 PJ-202AH plated-hole/lead-envelope mismatch (existing 1.60 × 1.00 mm drills versus required 3.50 × 1.00 mm and 3.00 × 1.00 mm). Schematic electrical check: 0 errors, 0 warnings. Partial coverage checks remain for VIN_PROTECTED current rating and C2/C3 part-card identification; 68 references are outside the parts set. These are incomplete evaluations, not additional confirmed electrical errors.

The checker recommends `pcbkit:BarrelJack_CUI_PJ-202AH_Horizontal`, but this is not permission to substitute it. Prior isolated replacement created copper, solder-mask and clearance conflicts. Preserve the active board until J1 copper/zone/mask geometry is redesigned and full DRC is clean.

## Factory preflight (local only; no upload)
Reran `pcbkit factory board.kicad_pcb --through-hole --json`. Local outputs were generated, but preflight release blockers still include J1. It lists 112 component placements: 43 factory-footprint oriented and 69 requiring manual preview review. H1–H4 are intentionally omitted from assembly placement/BOM. 46 component groups lack LCSC numbers; these are not automatically confirmed distributor shortages. Factory stock snapshot lists R3 (C1371014) and DS1–DS8 (C6671987) at zero; existing external distributor routes remain separate and must be rechecked at checkout. No factory quote, upload or manufacturing submission was made.

## Current public sourcing recheck
- AMPUL AM4262: current product page shows €5.86 excluding VAT and in stock. Nominal specification: 8 V DC, 1 A, 8 W, centre-positive, 5.5 × 2.1 mm plug, 1 m cable, IP22. Displayed delivery from €2.05 pickup / €3.69 address is for the page's selected/default country, not a Singapore quote. Regulation tolerance, ripple/noise and sufficient safety documentation remain unqualified. Use a current-limited 8.0 V bench supply for first bring-up. Source: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
- Yuzu custom keycaps: current custom page confirms US$1.10 per 1U below 45U; 20 × 1U arithmetic is US$22 before shipping/import. Custom profile, colours and legends; photo approval; production up to nine working days. Shipping page says US$15 to most countries, but exact Singapore rate is country/checkout-dependent and import fees may apply. Homepage currently says no minimums; FAQ has previously stated 10 keys, and either condition admits 20. KAM/MX and final artwork/installed fit remain provisional. Sources: https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/guides/orders/shipping
- J1 sourcing unchanged: JLCPCB lists Same Sky PJ-202AH C7435395 at US$1.306 each, but its parts-library stock is PCBA-only and cannot be shipped separately; DigiKey Singapore snapshot S$1.18 ex-GST at quantity one. Neither listing resolves active footprint plated-slot/copper fit. Sources: https://jlcpcb.com/partdetail/CUI-PJ202AH/C7435395 and https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450

## Enclosure and records
Enclosure project status remains dated active-board PETG output set `enclosure/out_active_20261227`, matched to active PCB hash, with 28/28 CAD checks. CAD-only; no physical fit or thermal test. Prior U10 model hotspot 91.8 °C at 50 °C ambient versus stated PETG 70 °C softening limit. PETG versus ASA and thermal mitigation remain unresolved. Do not print.

The canonical seven-sheet purchasing workbook remains the previously validated planning workbook; no workbook, BOM quantity, inventory ownership or manufacturing output changed. Procurement addendum distinguishes adapter, J1, custom caps, DS1–DS8, R3, switches, U5 socket and user-owned Y2. Y2 MPN/manufacturer remain blank; inspect physical marking and verify 5 V TTL pinout and 1 MHz output before fitting.

**Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.** No purchases, payments, supplier contact, factory upload, manufacturing submission or printing.

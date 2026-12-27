# Rev P scheduled verification — 27 December 2026, 11:18 SGT

## Starting point and source identity
- Checked the actual GitHub `main` history. The latest commit at the start of this run was `e4b5646bc008ae7e8f484beaaeb60c7ab8a2b6de` (the earlier 10:20 audit commit).
- Reopened PCBKit electrical project `pvooy7m2oxmlqdp6v` and enclosure project `pd3g6keqbojt7i36j`; read their saved statuses before work.
- Active electrical files in PCBKit remain `board.kicad_pcb` and `board.kicad_sch`: PCB SHA-256 `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`; schematic SHA-256 `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`. No electrical source file was changed.
- Root BOM lists Y2 as a user-owned 1.000 MHz TTL CPU oscillator, but exact manufacturer MPN is not recorded. This is a sourcing identity gap; do not replace it without confirming the physical part.

## J1 — important distinction and remaining uncertainty
- Active PCB footprint reference is `parts:BarrelJack_Pin2mm_PJ-202AH`, J1 at (225,175) mm, rotation 180°. Its custom library file is `parts.pretty/BarrelJack_Pin2mm_PJ-202AH.kicad_mod`.
- Current footprint pad sizes/drills: pads 1 and 2 are 2.6×2.0 mm lands with 1.6×1.0 mm oval drills; pad 3 is 2.0×2.6 mm with 1.0×1.6 mm oval drill. Centres are (225,175), (219,175), and (222,179.7) mm on the board.
- Same Sky datasheet revision 1.05, dated 24 July 2025, confirms PJ-202AH is a 5 A / 24 V right-angle THT jack with a Ø2.0 mm centre pin and 5.5×2.1 mm mating-plug standard. The drawing publishes a recommended PCB layout and terminal positions; a text-readable dimension table does not fully specify the plated-hole shape. The current custom oval drills therefore remain unqualified, but the previous reports' categorical statement that the drawing specifies particular elongated plated-slot dimensions should not be treated as established solely from the searchable text.
- JLCPCB listing for exact PJ-202AH / C7435395 currently surfaced US$1.3060 at quantity 1 and a stock snapshot of 136 (search result checked 27 Dec 2026; volatile). Parts bought into its library are for PCBA orders and cannot be shipped separately. DigiKey Singapore lists exact MPN CP-202AH-ND; the previously quoted S$1.18 ex-GST price is not a fresh price check.
- Decision remains: do not modify J1 footprint by guess. Obtain the manufacturer CAD/footprint file or physical sample and overlay/measure terminal cross-sections and fit before fabrication.

## KiCad library diagnostics
- PCBKit project root includes project-local `fp-lib-table`, `sym-lib-table`, `parts.pretty`, and `parts.kicad_sym`; the local tables do contain a `parts` entry.
- KiCad CLI rerun in this sandbox still reports 22 DRC library-configuration warnings (0 unconnected pads, 0 footprint errors) and 23 ERC footprint-link warnings (0 ERC errors). A temporary `KICAD_CONFIG_HOME` setup did not change the results. This is not clean configured-library sign-off; no global/user KiCad configuration was modified.
- PCBKit native source check is not represented here as a fresh successful run. Existing project status and prior audit recorded 0 native errors/warnings and 68 parts-set coverage notices. Y2 MPN gap remains.

## Current public sourcing refresh
- Yuzu homepage and FAQ were checked on 27 Dec 2026. Current homepage advertises US$64 for a standard 65% custom set, not a confirmed price for this project's exact 20-key set. Yuzu confirms custom legends/layout, KAM profile availability, standard MX cross-mount compatibility, custom photo approval, and production within up to 9 working days. The prior US$22 estimate (20 × US$1.10) came from an older public pricing snapshot and is not confirmed by current pricing. Obtain a current exact-20-key quote and Singapore shipping at checkout before treating it as the procurement price.
- AMPUL AM4262 was not freshly price-verified in this run. Its earlier €5.86 figure remains a dated indicative observation, not a current quote. Electrical regulation/ripple, safety evidence and Singapore landed cost remain open.
- No supplier was contacted and no cart/order/payment was made.

## Enclosure and manufacturing
- Enclosure project `pd3g6keqbojt7i36j` was inspected. Its active PETG output folder `enclosure/out_active_20261227` and manifest/report remain present. Prior report says 28/28 CAD checks pass and manifest matches the active PCB hash. This run did not regenerate geometry or physically test it.
- Physical fit, insert/heatsink fit and thermal testing remain open. The earlier U10 model hotspot (91.8 °C at 50 °C ambient) is a simulation warning requiring physical investigation, not a measured temperature. PETG versus older ASA archive remains undecided.
- GitHub multipart KiCad source archive remains stale; no replacement archive was generated or uploaded. Workbook copies and complete BOM/order/inventory reconciliation remain unresolved. No quantities or inventory ownership records were altered.

## Changes made this run
- Updated only the J1 and custom-keycap rows in `manufacturing/PROCUREMENT_ADDENDUM.csv` to correct stale pricing/evidence: JLCPCB exact-MPN listing is recorded with snapshot caveat; old Yuzu US$22 estimate is explicitly marked unconfirmed by current public pricing.
- No PCB, schematic, footprint, BOM quantities, workbook, Gerber, pick-and-place or enclosure geometry changed.
- No orders, payments, supplier contact, factory submissions, or printing.

## Disposition
**ENGINEERING CANDIDATE — FABRICATION HOLD.** Open items: J1 CAD/sample fit qualification; clean KiCad configured-library DRC/ERC; identify Y2 exact MPN; regenerate current KiCad source archive; reconcile workbook/BOM/order/inventory copies; obtain current exact-20-key quote and proof; qualify adapter output/safety and landed cost; choose PETG/ASA; physical enclosure and thermal tests; first-article electrical bring-up.

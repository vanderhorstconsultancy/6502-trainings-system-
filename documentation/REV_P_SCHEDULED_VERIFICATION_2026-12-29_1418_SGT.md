# Rev P scheduled verification — 29 December 2026, 14:18 SGT

## Baseline reopened
- Authoritative PCBKit project: Single Board Rev P, `pvooy7m2oxmlqdp6v`.
- Active PCB SHA-256: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`.
- Active schematic SHA-256: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`.
- Active DESIGN.md SHA-256 before this report: `e6f00e33a7b19a61780d4784286f473ea80a300c7723857d6022c61a049370c5`.
- GitHub main latest commit before this report: `dcb73e45a63fc17092b97cb70ab81123bf534131`.
- PCBKit project folder is not a Git checkout; GitHub updates were made through the connected GitHub API after source review.

## Electrical verification
- Native `pcbkit check board.kicad_sch board.kicad_pcb --json --all`: one PCB error, zero PCB warnings. Sole hard error: J1 PJ-202AH lead geometry versus active plated drills. 68 parts-card/clearance coverage entries remain unresolved or partial, largely because the local `parts` library is not configured in KiCad's library tables.
- KiCad CLI 10.0.9 DRC: zero unconnected pads and zero footprint errors; 22 local `parts` library-configuration warnings.
- KiCad CLI 10.0.9 ERC: zero electrical errors, 23 footprint-library configuration warnings.
- Active J1 pads: 1=VIN_RAW, 2=GND, 3=unconnected switched contact. Active drills: 1.6×1.0 mm on pads 1/2 and 1.0×1.6 mm on pad 3. Do not replace with the PCBKit catalogue footprint: previous dimensional comparison found 0/3 pad lands/holes matching within 0.03 mm.
- No schematic, PCB, footprint, copper, Gerber or electrical source was changed.

## New supplier evidence
- JLCPCB currently lists Same Sky PJ-202AH, part C7435395, at US$1.306 each for quantity 1 (US$1.078 at 10+), with 136 shown in stock and 107 available order quantity on the checked page. PCBA-library stock only, not separately shippable stock or proof of active footprint compatibility. Keep J1 procurement HOLD until footprint redesign and DRC. Source: https://jlcpcb.com/partdetail/CUI-PJ202AH/C7435395
- Same Sky datasheet rev 1.05 (24 Jul 2025) confirms PJ-202AH is a 5 A, 24 V, right-angle THT jack; recommended PCB layout is on page 2. Actual centre pin is Ø2.0 mm; mating plug standard is 5.5 mm OD / 2.1 mm ID. Source: https://www.sameskydevices.com/product/resource/pj-202ah.pdf
- AMPUL AM4262 remains dimensionally/polarity compatible: 8 V DC, 1 A, centre-positive, 5.5×2.1 mm. Current page lists €5.86 ex-VAT and in stock; selected-country delivery/landed cost and output regulation/ripple are not qualified. Keep current-limited 8.0 V bench supply for first bring-up. Source: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
- Yuzu custom keycap page currently lists US$1.10/1U below 45U; 20 × 1U = US$22 base. Shipping is US$15 to most countries; exact Singapore checkout is calculated at checkout and import fees may apply. Production up to 9 working days, photo approval before dispatch. KAM remains preferred, but exact legend proof and physical stem/case/adjacent-key clearance remain unapproved. Sources: https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/guides/orders/shipping

## BOM and workbook reconciliation
- Active manufacturing BOM: 112 rows; J1 identifies Same Sky PJ-202AH / LCSC-JLCPCB C7435395.
- Canonical PCBKit workbook: `release/05_purchasing/6502_RevP_Order_and_Inventory_CANONICAL_2026-12-28_1212_SGT.xlsx`, seven sheets; SHA-256 `a6cf24071f627b45fcc96a3e250bc3d1717c82412e2c1217ed5631ea5b8bf59d`.
- Workbook J1 rows in Current PCB BOM, Mouser Search and Inventory Check consistently identify PJ-202AH and explicitly hold purchasing pending footprint correction. Workbook opened and inspected with openpyxl 3.1.5. No workbook edit was needed.
- Initial comparison found the GitHub workbook was stale. The canonical PCBKit workbook was then synchronized to GitHub in commit `32eed9a29b905881bd928bc65188eb8613130021`. The resulting GitHub blob SHA `5293ed3bfa8216a475e2bf203694a7f32ace15cb` exactly matches the local `git hash-object` result for the canonical seven-sheet workbook. The obsolete pre-reconciliation backup was not uploaded.

## Enclosure and assembly
- Separate enclosure PCBKit project: `pd3g6keqbojt7i36j`; dated STEP/GLB/STL/3MF outputs and 28/28 CAD geometry report remain present.
- Enclosure is PETG. Modelled U10 hotspot remains 91.8°C at 50°C ambient versus 70°C stated PETG softening reference. CAD checks do not establish thermal or physical qualification. Do not print.
- 69 factory placement previews, H1–H4 mechanical-hole policy, Y2 physical identity/output verification and local KiCad `parts` library configuration remain open.

## Disposition
**ENGINEERING CANDIDATE — FABRICATION HOLD.** No orders, payments, supplier contact, factory uploads, manufacturing submissions or printing. No active electrical design or manufacturing geometry was modified.

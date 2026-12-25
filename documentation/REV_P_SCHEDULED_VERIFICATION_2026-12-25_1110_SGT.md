# Rev P scheduled verification — 25 December 2026, 11:10 SGT

**Disposition: HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**

## Starting state
- Queried GitHub `main`; latest commit before this audit: `8bf5040c4c0defc9537a6a023545e990f6c2a73d`.
- Reopened PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v` and read its saved status before work.
- Rechecked the repository release status and 10:13 audit before making any change.

## Active electrical source
Ran on the authoritative PCBKit root:
```
pcbkit check board.kicad_sch board.kicad_pcb --json --all
```
Result: exit 0, **0 errors and 4 warnings**, all intentional board-only mounting-hole footprints H1–H4. Schematic findings: 0. The 69 `not_in_the_set` messages are parts-catalogue/MPN coverage gaps, not electrical errors.

Active source hashes remain:
- PCB: `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`
- Schematic: `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`

No schematic, PCB, net, footprint, BOM quantity or clearance setting was changed.

## U5 socket — stronger drawing evidence, physical fit still open
Fresh Rapid Electronics product page for TruConnect 22-1727 continues to list six stock, order multiples of five, £1.12 each at 5+ ex VAT. The manufacturer's drawing confirms a 24-pin, 0.6-inch socket, 15.24 mm row pitch, 2.54 mm lead pitch and Ø0.80 ±0.03 mm recommended PCB hole. Rapid lists 4.3 mm height above PCB and body dimensions 30.5 × 17.7 mm.
- Product: https://www.rapidonline.com/truconnect-low-profile-turned-pin-dil-sockets-63764
- Drawing: https://static.rapidonline.com/pdf/63764_v1.pdf

Inspected the active board with KiCad pcbnew:
- U5 footprint: `DIP-24_W15.24mm_Socket`, 24 pads, nominal 0.80 mm drills.
- U5 footprint bounding box: X 186.822–219.555 mm, Y 41.205–59.555 mm.
- Nearest neighbouring footprint bounding-box edge gap: R3, 3.23 mm; C14, 6.00 mm; C23, 8.05 mm.
- No neighbouring footprint bounding boxes overlap U5's footprint bounding box.

This is only a 2D footprint-envelope check. It does **not** prove body/lead/hand-solder access clearance: R3 is close enough that the actual socket housing, axial resistor body and lead forming must be checked in a complete 3D model or with physical samples. Keep U5 as drawing-qualified candidate only; do not approve purchase or replace the E-TEC comparison.

## Keycaps — current official Yuzu evidence
Fresh official Yuzu pages checked 25 Dec:
- Custom 1U keys below 45u: US$1.10/u; 20 keys = **US$22 base**.
- KAM profile is a selectable uniform profile; KAM specifications state MX cross stem, PBT, 9.05 mm uniform height.
- Yuzu's compatibility guide confirms Cherry/KAM/PBS have MX cross stems and standard MX spacing (19.05 mm).
- Custom design supports individual legends/colours and photo approval; production up to nine working days.
Sources:
  - https://yuzukeycaps.com/custom-keycaps
  - https://yuzukeycaps.com/guides/keycap-profiles/kam
  - https://yuzukeycaps.com/guides/keycap-profiles

This confirms the product route and stem/profile compatibility at a general level, not the final 20-key artwork, delivered Singapore price, or case/adjacent-key clearance. No design was submitted to cart or ordered.

## Adapter — current search result
Fresh search found no exact adapter meeting all required constraints: regulated 8 V DC, at least 1 A, centre-positive, 5.5 mm OD × 2.00 mm ID. The surfaced 8 V / 1 A Jex product is out of stock and uses a 5.5 × 2.1 mm plug; AMPUL's 8 V / 1 A product also uses 5.5 × 2.1 mm. Both remain incompatible with the documented 2.00 mm jack.
- Jex: https://www.jex-electronics.com/pa8v1a.html
- AMPUL: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
Continue current-limited 8.0 V bench-supply bring-up; do not use 2.1 or 2.5 mm plugs.

## Manufacturing and records
The current PCBKit audit candidate remains `audit_20261225_0513/factory_tht/`: 116 placement rows (112 electrical references + H1–H4), 81 grouped BOM lines. The committed `manufacturing/PICKPLACE_ALL_FRONT.csv` still has 109 references and omits C14, C31 and C32. The 116-row candidate is not released: 74 placements need visual factory-preview review, and H1–H4 require explicit mechanical-only treatment in the factory export. Factory snapshot also flags R3 (C1371014) and DS1–DS8 (C6671987) at zero stock; manual-source path must be reconciled before a build.

The separate case project still has an older PCB hash and the sandbox lacks OCP/CadQuery; no current-board STEP/STL/GLB was generated. Historical case files remain unqualified. The current purchasing workbook/inventory files exist in the GitHub release tree, but their U5-related cell reconciliation remains open; do not overwrite the more conservative PCBKit-local copy.

## Next gates
1. Inspect U5/R3 actual body clearance in a current 3D model or with physical samples.
2. Visually review all 116 placements and reconcile the 109-reference stale placement CSV.
3. Keep H1–H4 as mechanical-only records, separate from electrical BOM semantics, and make the factory package explicitly accept them.
4. Resolve R3 and display sourcing/stock path.
5. Obtain Yuzu's 20-legend KAM proof and verify installed clearance.
6. Qualify exact adapter; restore OCP/CadQuery and rebase the enclosure.
7. Reconcile workbook, order lists and inventory only after source facts are verified.

No orders, payments, quote uploads, fabrication submissions or paid prints. **Release remains HOLD.**

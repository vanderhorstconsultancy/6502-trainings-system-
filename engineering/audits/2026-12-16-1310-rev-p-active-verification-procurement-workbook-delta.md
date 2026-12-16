# Rev P active verification and procurement delta — 16 December 2026, 13:10 SGT

## Baseline
- GitHub main head at start: a87253c159de8df5533497f56d012b59607c3888 (verified from repository commits API).
- PCBKit project: pvooy7m2oxmlqdp6v; active root board: board.kicad_pcb; schematic: board.kicad_sch.
- No source design files were changed in this run.

## Fresh PCBKit verification
- Active PCB syntax: no syntax problems.
- KiCad PCB DRC: no violations; nothing unconnected.
- PCB/schematic comparison reports four extra PCB footprints: H1 (6,194), H4 (229,6), H3 (6,6), H2 (229,194) mm. These are the four intentional mechanical mounting holes documented in the design history; still an explicit cross-file difference.
- Active schematic syntax: no syntax problems.
- KiCad ERC: no violations.
- Explicit enclosure check on board.kicad_pcb completed: ALL 36 CHECKS PASS.
- Board: 240.0 × 200.0 mm, 1.6 mm; enclosure base 245.7 × 205.7 × 14.1 mm; top 250 × 210 × 40 mm; both fit 256 mm printer envelope. Largest modelled part overlap 0.0000 mm³. Minimum listed clearance 2.50 mm to Aavid 523002B00000G heatsink. CAD-only checks do not establish print tolerance, physical fit, structural strength or thermal performance.

## Purchasing facts checked 16 Dec 2026
- J1 remains Same Sky/CUI PJ-102A. Its datasheet states 2.0 mm centre pin, 5.5 mm mating OD, 3 contacts, 2.5 A; reference: https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/PJ-102A/275425 . Retain current footprint and three PCB holes. Adapter procurement remains open: require regulated 8 V DC preferred, at least 1 A, centre-positive, 5.5 mm OD / exact 2.0 mm ID plug. No fully qualified Singapore-compliant adapter found in this search. Do not treat a generic 2.1 mm plug as confirmed compatible.
- Krome current custom OEM 1U PBT text keycap builder is listed at £9.60 each, tax included, shipping calculated separately; 20 individually priced caps would be £192 before any shipping/import charges. Page states Cherry MX-style fit, UV printing, individual units, custom mock-up in 1–3 working days; https://www.kromekeycaps.com/collections/cyo-individual-keycaps/products/create-your-own-custom-keycap . This is not the earlier £3/cap quote; the £3 option is not revalidated here. Exact legend proof (0–9, A–F, R, G, S, X), stem confirmation, colour and landed shipping remain open.
- U5 E-TEC LOP-624-S083-95 remains only a dimensional lead from previous research, not qualified purchase; confirm 0.80 mm drill compatibility and current landed MOQ/price before BOM promotion.

## Workbook consistency audit
- Three unversioned 31,057-byte purchasing workbook copies in PCBKit release tree are byte-identical: SHA256 e7a4d1005b9dc0f9d07d646c119feef69dcdc07af9b25a6a0f708ee1792599b3 (release/01_manufacturing, release/04_order_pack, release/05_purchasing).
- The dated 2026-12-07 workbook differs (26,372 bytes; SHA256 d9d9b02c693c32cb6d3169bc46d89b5da34103858741c5b54eee6bd9557ebe32).
- The 2026-12-09 order-pack workbook also differs (31,391 bytes; SHA256 a83ba5fbe378ad9fd6e7462729ec32750bebcf65c6de80a640ac22825637c2b0).
- These are separate historical snapshots; no workbook was overwritten. Reconcile source-of-truth and dated pack contents before any release repack.
- Manufacturing artifacts exist in release tree: Gerber/drill ZIPs, reinforced enclosure ZIP, STL and 3MF plates. Their presence is not proof of matching current active PCB; prior audit found release/04_design PCB mismatch. Re-export from the verified active board and compare before using an order pack.

## Remaining prototype holds
1. Exact compliant 8 V / >=1 A / centre-positive / 5.5 × 2.0 mm supply.
2. U5 DIP-24 socket with 0.80 mm drill and realistic landed price/MOQ.
3. Exact 20-key cap legend proof and landed quote.
4. Review 46 missing factory placement codes and all rotations.
5. Physical tests: L7805 temperature, MAX7219 5 V ripple/load transient, clock integrity, enclosure fit and strength.
6. Reconcile older PCB release snapshot and multiple workbook versions before publishing one canonical order pack.

## Disposition
Fresh PCB DRC and schematic ERC are clean; four intentional mounting-hole differences remain in comparison. Enclosure CAD check passes 36/36. These results do not constitute production approval. No BOM, purchasing workbook, PCB, schematic or enclosure source was modified. No order, payment, supplier contact or print job was made.

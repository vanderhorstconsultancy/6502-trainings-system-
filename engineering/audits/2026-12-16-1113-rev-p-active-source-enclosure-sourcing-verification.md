# Rev P active-source verification and procurement update — 16 December 2026, 11:13 SGT

## Source reviewed
- GitHub `main` head at start of this review: `dc4815ef9b21eaf4b080382af4ba7b16da071fd3`.
- PCBKit project: `pvooy7m2oxmlqdp6v`, Rev P single-board project.
- Active project files: root `board.kicad_pcb` and `board.kicad_sch`.
- Root PCB SHA-256: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`.
- Root schematic SHA-256: `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`.

## Fresh KiCad / PCBKit verification
- PCBKit KiCad check of `board.kicad_pcb`: no syntax problems, zero DRC violations and nothing unconnected.
- Schematic/PCB comparator reports four extra PCB footprints only: H1–H4 mounting holes at (6,194), (229,6), (6,6), and (229,194) mm. These are the intended PCB-only mounting holes; no shared-pad net mismatch was reported.
- PCBKit KiCad check of `board.kicad_sch`: no syntax problems and no ERC violations.
- Standalone headless KiCad 10 ERC emitted 23 footprint-link warnings because the local custom `parts` footprint library is not enabled in that command's configuration; zero ERC errors. Use PCBKit's configured check as the current verification result.
- PCB DRC via standalone CLI exceeded the command time limit; PCBKit's configured DRC completed successfully.

## Enclosure
- Fresh PCBKit enclosure check on `board.kicad_pcb`: ALL 36 checks pass.
- ASA base 245.7 × 205.7 × 14.1 mm; top 250.0 × 210.0 × 40.0 mm. Both fit 256 mm printer envelope.
- Zero modelled overlaps. Minimum top-to-heatsink clearance 2.50 mm. Keycap envelope, connector access, ZIF lever access, mounting inserts and M3 screws all pass the CAD checks.
- This remains a CAD result, not a printed-part fit or thermal test.

## Release-source consistency finding
The active root PCB is byte-identical to `release/ORDER_PACK_2026-12-09/04_DESIGN_SOURCE/board.kicad_pcb`, but differs from `release/04_design/board.kicad_pcb` (different SHA-256). The active root schematic is byte-identical to both corresponding release schematic copies. Treat the order-pack source as the current matching source set; the older `release/04_design` PCB copy needs reconciliation before using that folder for fabrication. No files were overwritten in this run.

## Sourcing refresh
- **J1 / adapter:** CUI PJ-102A datasheet explicitly specifies a 2.0 mm centre pin and 5.5 mm plug OD; retain the current PCB footprint. Do not assume a 2.1 mm plug is a fit. No 8 V, ≥1 A, regulated, centre-positive, exact 5.5 × 2.0 mm adapter with a verified Singapore-compliant model was found in this search. Common local examples with 2.5 mm plugs are not suitable. The 8 V adapter remains unresolved. See CUI datasheet: https://www.rxelectronics.sg/datasheet/4c/pj-102a.pdf
- **U5 DIP-24 socket:** E-TEC LOP-624-S083-95 remains a dimensional lead; E-TEC catalogue lists the 24-pin 15.24 mm row-spacing variant. The 0.80 mm PCB drill compatibility and a Singapore landed quote have not both been independently established. Keep U5 on hold; do not enlarge the holes. E-TEC catalogue: https://www.e-tec.asia/fileadmin/user_upload/CatalogDownload/PDF/IC-10.pdf
- **Keycaps:** Krome's text-only custom PBT 1U listing is £3 each; 20 caps = £60 before shipping/tax. Listing states Cherry MX-style compatibility and UV-printed text, but no proof for the exact 20 legends has been approved. This is the best low-cost candidate, not an order-ready selection. Product: https://www.kromekeycaps.com/products/customise-your-own-pbt-keycaps-any-row-lots-of-colours
- Singapore AC adaptors are controlled goods under the Consumer Product Safety Office; verify applicable Safety Mark/registration for the exact model before purchase. https://www.consumerproductsafety.gov.sg/files/cps-info-booklet.pdf

## Purchasing and release controls
- Existing purchasing reconciliation (14 Dec) remains the authority: `purchasing/` is canonical and `release/05_purchasing/` is its mirror; the PCB-derived BOM is a separate artifact and must not be overwritten by the sourcing BOM.
- No BOM, order list, inventory checklist or workbook values were changed because no new component or adapter is sufficiently qualified for procurement. Do not enter estimated prices as quotes.
- Existing outstanding risks remain: 46/112 placement codes missing; U5 unresolved; adapter unresolved; keycap proof/shipping unresolved; 7805 thermal model and MAX7219 supply-ripple model require first-article measurements.
- No purchase, payment, supplier contact, print job, or irreversible external action was made.

**Disposition:** engineering candidate for a controlled first prototype only. Not a manufacturing approval or production release.

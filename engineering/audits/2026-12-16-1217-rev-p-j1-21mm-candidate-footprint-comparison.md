# Rev P power-jack replacement footprint comparison — 16 December 2026, 12:17 SGT

## Baseline reviewed
- GitHub `main` head at start: `b8b75ec006450c2d14c977011f3c2611ec48e08e`.
- PCBKit project: `pvooy7m2oxmlqdp6v`, active root board `board.kicad_pcb`.
- Active J1 is CUI PJ-102A, library footprint `BarrelJack_Pin2mm_PJ-102A`.
- PCBKit's local KiCad inspection confirms J1 at (225.0, 175.0) mm, rotated 180 degrees. Hole drills: pad 1 1.6 × 1.0 mm at (225,175); pad 2 1.6 × 1.0 mm at (219,175); pad 3 1.0 × 1.6 mm at (222,179.7). Thus the existing footprint's terminal centres relative to pad 1 are (0,0), (-6,0), and (-3,+4.7) mm.

## 5.5 × 2.1 mm candidate checked
Tensility 54-00129 is a genuine 5.5 mm OD / 2.1 mm ID, right-angle through-hole jack, rated 6 A. DigiKey Singapore listed SGD 1.21 each (SGD 1.3189 including VAT) and 32,166 in stock when indexed; distributor lead time listed as 18 weeks. This is a live listing snapshot, not a quote or reservation:
- Manufacturer: https://www.tensility.com/products/54-00129
- DigiKey Singapore: https://www.digikey.sg/en/products/detail/tensility-international-corp/54-00129/9685438
- Manufacturer drawing mirrored as PDF: https://datasheet.lcsc.com/datasheet/pdf/7eecf16ae34a301f8c18ff3fdf3de7e1.pdf?productCode=C19856737

The published drawing shows three terminal positions A/B/C at horizontal drawing coordinates 13.6/7.7/10.8 mm, with a 4.7 mm vertical dimension and terminal widths/heights called out separately. That is not the same terminal-centre pattern as the existing PJ-102A footprint. The 54-00129 is therefore **not approved as a drop-in replacement**. A new footprint, electrical pin mapping, board-edge access and enclosure-opening review would be required if this part were ever selected. No such changes were made.

## Decision retained
The user's accepted direction remains to retain the current PJ-102A and its PCB holes. The required adapter remains regulated 8 V DC preferred, at least 1 A, centre-positive, with a 5.5 mm OD / exact 2.0 mm ID plug. Do not substitute a generic 2.1 mm plug. The 54-00129 is useful as a documented comparison candidate only; it does not resolve the adapter procurement hold.

## Verification status this run
- Local KiCad inspection successfully loaded the active root board and read J1's footprint and drilled-hole coordinates.
- PCBKit `check` was attempted twice but the project host returned “Your computer went away”; no fresh ERC/DRC result is claimed.
- PCBKit enclosure check on explicit root `board.kicad_pcb` started but reported that its build/check was still running on repeated polls; no new enclosure pass is claimed. The previous completed 36/36 check remains the last recorded result.
- Purchasing files, BOMs, inventory CSVs, workbook, schematic, PCB and enclosure source were not modified. No purchase, payment, supplier contact or print job was made.

**Disposition:** keep the existing J1 design and adapter specification. The first prototype remains on engineering hold pending an exact adapter, U5 socket and keycap proof, factory placement review, and physical thermal/5 V ripple tests.

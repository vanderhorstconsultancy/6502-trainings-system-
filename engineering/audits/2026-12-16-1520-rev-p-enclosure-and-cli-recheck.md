# Rev P active-board and enclosure recheck — 2026-12-16 15:20 SGT

## Baseline
Reviewed GitHub `main` at `6184cbb3514c56d7c962cf9d68e8d5a4f6c4d391` and PCBKit project `pvooy7m2oxmlqdp6v` (6502 Hexadecimal Microcomputer Trainer — Single Board Rev P). The project root active design files are `board.kicad_pcb` (Dec 8 09:17) and `board.kicad_sch` (Dec 8 04:20). No design files were modified.

## Fresh enclosure verification
Ran PCBKit enclosure check explicitly against `board.kicad_pcb` (the project contains 148 board files, so the board argument is essential). Result: **ALL 36 CHECKS PASS**.
- Active board 240.0 x 200.0 mm, 1.6 mm thick; mounting holes at (6,6), (229,6), (6,194), (229,194), each 3.2 mm.
- ASA base 245.7 x 205.7 x 14.1 mm; top 250.0 x 210.0 x 40.0 mm. Both fit the 256 mm printer envelope and each is a closed solid.
- 10 placed enclosure parts against 135 board solids: zero overlap; 13 near pairs: zero overlap.
- Minimum reported clearance is 2.50 mm from top to Aavid 523002B00000G TO-220 heatsink.
- Display sight lines, EEPROM ZIF lever access, J3/J4/JP1 access, 1U keycap clearance, barrel-plug/cable clearance, and M3 inserts/screws all passed the CAD checks.
This is CAD geometry only; printed fit, tolerances, material strength, screw retention and thermal behaviour remain untested.

## Independent KiCad CLI check — configuration warnings, not clean sign-off
Ran `kicad-cli sch erc board.kicad_sch` and `kicad-cli pcb drc board.kicad_pcb` in the PCBKit project sandbox.
- ERC: 23 warnings, **0 errors**. Warnings identify missing/unconfigured footprint library nickname `parts` (plus an empty library link); ignored checks are listed by KiCad. These are configuration/library-link warnings, not 23 electrical shorts.
- DRC: 22 warnings, **0 unconnected items**, **0 footprint errors**. All displayed violations are local override warnings that footprint library `parts` is not enabled in this CLI configuration.
- PCBKit's own `check` endpoint returned transient `Your computer went away` during this run.
Do not describe this as a fresh zero-warning ERC/DRC pass. Re-run using a properly configured project-local `fp-lib-table` / `sym-lib-table` and the PCBKit checker when its service is available; inspect actual DRC rule violations after library warnings are removed.

## Sourcing update
### Keycaps — price now supported by the exact product page
Krome's **Create Your Own Custom OEM Text Keycap** listing currently states £3.00 each, individually sold, 1U OEM profile, PBT, UV-printed text, Cherry MX-style stem, and R1–R4 row choices. Twenty caps calculate to **£60 before shipping**. The seller says shipping is calculated at checkout and mock-up is provided before production. This is a credible price candidate, not a final landed quote; obtain and inspect the exact 20 legends before any custom order.
Product: https://www.kromekeycaps.com/products/customise-your-own-pbt-keycaps-any-row-lots-of-colours
The required 20 legends remain exactly `0 1 2 3 / 4 5 6 7 / 8 9 A B / C D E F / R G S X`; no Shift key and no additional letters.
### U5 DIP-24
E-TEC LOP-624-S083-95 remains a candidate. RS Singapore's product information explicitly says the E-TEC low-profile sockets are for standard Ø0.8 mm PCB holes, supporting nominal drill compatibility. Enrgtech lists 18 pieces per tube at £5.05 each (£90.90 ex VAT) and pre-order/lead-time enquiry, so it is uneconomic for one prototype. Still obtain confirmation of this exact part's tail geometry/finished-hole tolerance before procurement; do not enlarge board holes.
RS listing: https://sg.rs-online.com/web/p/dil-sockets/6154967
Manufacturer catalogue: https://www.e-tec.cn/documents/catalogs/IC-10.pdf
Enrgtech listing: https://www.enrgtech.co.uk/product/dil-sockets/ET14136318/LOP-624-S083-95
### Power adapter
No currently orderable 8 V, >=1 A, regulated, centre-positive adapter with the exact 5.5 x 2.0 mm plug and documented Singapore compliance was found in this run. A 9 V / 1 A POSC09100A datasheet candidate is shown with a 5.5 x 2.1 mm centre-positive plug, so it is not a match for the existing PJ-102A and is not adopted. Keep J1 and the existing PCB footprint unchanged. Do not assume 2.1 mm plug fit. The 8 V preferred adapter remains unresolved.
Reference for rejected 9 V adapter drawing: https://storage.googleapis.com/allegro-offer-attachments/6ebcc2dab144a52a1861e0ba3fc5e62a70c43f645cb9aa4a7bf526563958a34c#page=3

## Release and purchasing discipline
The current repository contains the order/inventory workbook, full BOM, supplier order lists, inventory checklist, order pack and dated reconciliation documents. No prices or statuses were propagated into these files because shipping, exact U5 tail tolerance, adapter compliance and keycap proof are not settled. Do not overwrite historical workbook variants or release folders until the active source is formally reconciled and compared. No Gerbers, drill files, STEP/STL/3MF outputs were regenerated in this run.

## Outstanding prototype holds
1. Obtain a matching 5.5 x 2.0 mm, regulated 8 V DC, >=1 A, centre-positive adapter with verifiable Singapore compliance; alternatively, formally evaluate a different input voltage against the 7805 thermal budget before choosing it.
2. Confirm U5 exact tail geometry/finished-hole compatibility and find a practical one-piece source.
3. Request and approve the exact 20-key legend/profile/colour mock-up; obtain Singapore shipping and landed cost. Custom caps may be non-returnable.
4. Resolve 46 of 112 factory placement codes and rotations.
5. Configure KiCad local libraries and repeat electrical/board checks without the current library warnings.
6. Physically test regulator temperature, +5 V rail ripple, 1 MHz clock, enclosure fit and strength.

**Disposition: engineering candidate only; not approved for manufacture. No purchases, payments, supplier contact, or irreversible actions were made.**

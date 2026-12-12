# Rev P active-project verification — 12 Dec 2026, 16:18 SGT

## Source identity and repository baseline
- Reopened PCBKit project `pvooy7m2oxmlqdp6v` (6502 Hexadecimal Microcomputer Trainer — Single Board Rev P).
- Active root files are `board.kicad_sch` and `board.kicad_pcb`; the project also contains many archived PCB alternatives. The PCBKit project directory is not a Git checkout.
- Active schematic SHA-256: `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`.
- Active PCB SHA-256: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`.
- GitHub `main` was reviewed before any write. Latest baseline commit at start of this run: `4303cf05ec5edf668fd0b4f84d6caddf6610351d`.

## Fresh checks
- Explicit KiCad check of active `board.kicad_sch`: no syntax problems; ERC reports no violations.
- Explicit KiCad check of active `board.kicad_pcb`: no syntax problems; DRC reports no violations and nothing unconnected. The schematic/PCB comparator reports only H1–H4 as extra PCB footprints at the four mounting-hole positions; these are intentional mechanical mounting holes, not connected-pad mismatches.
- Fresh active-board enclosure check: **36/36 checks pass, zero failed**. Board 240.0 × 200.0 mm, 1.6 mm thick. Base 245.7 × 205.7 × 14.1 mm and top 250.0 × 210.0 × 40.0 mm each fit the 256 mm printer envelope. Largest overlap 0.0000 mm3. Minimum top-to-Aavid 523002B00000G heatsink gap 2.50 mm. Display sight lines, ZIF lever access, connector access, 1U keycap envelope, barrel plug access, M3 inserts and M3 × 8 screws pass the CAD checks.
- This is CAD verification only. No fresh print strength, printed fit, regulator temperature or electrical-load measurement is implied.

## Fresh procurement evidence
- DigiKey Singapore's current listing for CNC Tech `245-24-1-06` identifies current DigiKey SKU `1175-2554-ND` (not the older `1175-1480-ND` previously recorded), 24-position through-hole kinked-pin socket, 2.54 mm post pitch, 15.24 mm row spacing, 3.15 mm termination-post length, 806 listed in stock, S$1.47 each (S$1.6023 incl. VAT as displayed). The accessible attribute list still does not state the post diameter. PCB U5 requires 0.80 mm drill, so the socket is a strong geometric candidate but is **not fully dimensionally approved**. Do not silently replace the existing SKU in the BOM until lead diameter is confirmed from manufacturer drawing or supplier.
- Ktechs Singapore currently lists White on Black with Sublegends at S$35, in stock, 143 keys, Cherry profile, PBT, dye-sublimated, with Korean/Japanese/Arabic sublegend choices. Product page does not expose a complete key-by-key kit contents diagram or confirm the exact 20 required 1U positions. It is a strong candidate, not an approved final kit; obtain seller confirmation of 0–9, A–F, R, G, S, X in 1U and of the required sublegend variant before changing purchasing records.
- PJ-102A datasheet confirms the jack's 5.5 mm outer barrel and 2.0 mm centre pin. The adapter search did not establish a regulated 8 V, ≥1 A, centre-positive supply with that exact 5.5 × 2.0 mm plug. Generic adjustable supplies and listings with 5.5 × 2.1 mm or 5.5 × 2.5 mm plugs remain unapproved. Do not assume a 2.1 mm plug fits.

## Release and purchasing disposition
- No schematic, PCB, enclosure source, BOM, order-list, inventory checklist or workbook files were modified.
- No orders, payments, purchases or irreversible external changes were made.
- No Gerber export or factory placement preview was regenerated in this run; the repository's previous fabrication package remains the previously recorded export, not a newly validated factory preview.
- Existing 46/112 LCSC/JLCPCB code gap remains a turnkey-assembly blocker; bare-board fabrication is a separate path.
- Known first-article risks remain: modelled L7805 thermal concern (93.2 °C board prediction at 50 °C ambient under the documented scenario), modelled MAX7219 U6 +5 V PDN peak (3.2 Ω at 37.6 MHz versus 1.64 Ω target), physical heatsink/case fit, full-load rail ripple, clocks, UART, keypad, display and EEPROM CE/OE/WE timing/readback.
- User-approved prototype evaluations remain in force: retain the 2.50 mm CAD heatsink clearance and evaluate the 5 V PDN concern on the first board rather than delaying solely on the model. These are not production sign-offs.

**Disposition: first-prototype candidate only; not production-approved and not turnkey-assembly-ready.**

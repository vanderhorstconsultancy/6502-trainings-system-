# Rev P scheduled audit — 9 Dec 2026, 22:16 SGT

## Source reviewed
- GitHub `main`: `hardware/kicad/REV_P_STATUS.md` and `purchasing/README.md` fetched before work.
- Active PCBKit project: `pvooy7m2oxmlqdp6v` (6502 Hexadecimal Microcomputer Trainer — Single Board Rev P).
- Active source files explicitly selected: root `board.kicad_pcb` and `board.kicad_sch`.
- SHA-256 unchanged: PCB `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`; schematic `e6393636eb9bfc07950441f93089445abc416f66726ce607cb98021238dd0427`.

## Fresh checks
- PCB syntax clean; KiCad DRC: no violations, nothing unconnected.
- PCB-to-schematic comparison reports exactly four extra PCB footprints: H1 (6,194), H2 (229,194), H3 (6,6), H4 (229,6) mm. These are the four intended mechanical mounting holes. This is not literal zero-difference parity; no electrical pad/net mismatch was reported.
- Schematic syntax clean; ERC: no violations.
- Enclosure check against explicit active board: **36/36 checks pass**. Base 245.7 x 205.7 x 14.1 mm; top 250.0 x 210.0 x 40.0 mm; both closed solids fit 256 x 256 x 256 mm. 135 board solids have known heights; no overlaps; minimum roof-to-Aavid 523002B00000G clearance 2.50 mm. Display, keypad, ZIF, connector, barrel plug/cable, M3 insert and screw checks pass. CAD fit is not a structural/impact test.

## Fresh manufacturing export
- Regenerated with KiCad/PCBKit from active root `board.kicad_pcb`: [board-fab.zip](https://pcbkit.io/api/downloads/8ac789cb-ec9c-4a1f-9796-98591826cb9f/board-fab.zip) (temporary link, about one week).
- Two copper layers, 240.0 x 200.0 mm, closed outline, 10 Gerbers; 1,012 plated holes (3 slots), 64 NPTH; 112 placements (109 top, 3 bottom); 81 grouped BOM lines / 112 parts.
- 46/112 parts have no JLCPCB/LCSC assembly code. This is bare-board fabrication plus manual sourcing/assembly, not turnkey assembly. Placement rotations and footprint orientation must still be checked in the factory preview before submitting.
- The source CSV audit found 112 rows in each of `manufacturing/BOM.csv`, `purchasing/Full_BOM_with_Sourcing.csv` and `release/04_order_pack/Current_PCB_BOM.csv`; each is 19,778 bytes. The purchasing workbook is 27,265 bytes and the release workbook is the same size. These files remain dated 8 Dec and have not been reconciled to today's fresh export. `manufacturing/BOM_missing_MPN.csv` contains only its header; this is distinct from the 46 missing JLCPCB assembly codes. Do not conflate missing assembly codes with missing manufacturer MPNs.

## Fresh physical-model warnings
- Heat model, 50 C still-air and current enclosure: U10 L7805 board location reaches 93.2 C against 85 C model limit; model assigns U10 1.13 W. Junction temperature is higher than board temperature. This is a model warning, not a measured temperature or junction estimate. The previous user decision accepted the 5 V PDN issue for first-prototype evaluation, but does not waive the separate U10 thermal concern. Record regulator/heatsink temperature and loaded input/output voltage during bring-up; reassess before prolonged operation.
- +5 V PDN model: U6 MAX7219 peak 3.2 ohm at 37.6 MHz versus 1.64 ohm target; 152 mA step model predicts 487 mV. Several bypass capacitors are distant (e.g. U13 28.4 mm, U3 13.0 mm, U5 9.94 mm). This is simulated, not measured. As previously agreed, evaluate on first prototype and measure ripple directly at U6 under full display load.

## Procurement / release disposition
- Adapter remains unresolved: regulated 8 V DC, >=1 A, centre-positive, exact 5.5 x 2.0 mm plug for CUI PJ-102A. Do not substitute 5.5 x 2.1 or 5.5 x 2.5 mm without verified compatibility. 9 V is fallback only after loaded headroom/thermal review.
- Key legends are fixed: `0–9, A–F, R, G, S, X`. The SGD 35 143-key Ktechs PBT set remains provisional until seller confirms all 20 individual 1U legends and the required Cherry-MX cross/profile.
- No edits were made to schematic, PCB, BOM, workbook, inventory or order lists because a controlled per-reference comparison and fresh supplier quote refresh have not been completed. No order, payment or irreversible external action was taken.
- **Disposition: first-prototype candidate only, not production-approved.** Before fabrication submission inspect factory Gerber/placement preview. Before extended powered operation, address or explicitly accept the U10 thermal risk; then measure thermal behaviour, +5 V ripple at U6, clocks, UART, keypad, EEPROM timing and full-image readback.

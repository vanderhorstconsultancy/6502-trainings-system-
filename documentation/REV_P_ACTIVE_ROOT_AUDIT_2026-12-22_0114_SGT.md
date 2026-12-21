# Rev P active-root audit — 22 December 2026, 01:14 SGT

## Scope and source identity

Reviewed GitHub `main`, the active PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v`, and the separate saved enclosure project `pd3g6keqbojt7i36j` before making any changes. The active PCBKit project explicitly names root `board.kicad_pcb`; its root schematic is `board.kicad_sch`.

Active PCB SHA-256: `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f`.
Active schematic SHA-256: `40632c665f4bc92237eb83cdf769eede6056d788be1c8366f0e028274ecebfda`.

The active PCB hash agrees with the source-board hash recorded in the separate enclosure manifest. The PCBKit project is not a Git checkout; it is not automatically synchronized with GitHub.

## Fresh native check — active root only

Ran `pcbkit check board.kicad_pcb board.kicad_sch --json` (not the whole project, which contains many archived/trial boards).

- **3 errors total.**
- PCB: 1 `footprint_lands` error at SW21. The custom `PB_OMRON_B3F-1000` footprint places pad 2 where the B3F-1000 library card expects pad 3, and vice versa.
- Schematic: 2 `joined_apart` errors. Pins 1 and 3 (internally joined) are on RESET_N and GND; pins 2 and 4 (internally joined) are also split across RESET_N and GND.
- PCB warnings: 4 board-only H1–H4 mounting-hole footprints and 11 stacked/overlapping same-net track segments.
- The H1–H4 locations are the four intended corner mounting holes. They remain warnings because they are not represented in the schematic/BOM; no electrical equivalence should be inferred from that fact.

The Omron B3F documentation identifies the four terminal positions and internal contact pairs. It does not justify blindly swapping schematic nets or editing only the footprint: the symbol pin numbering, physical bottom-view/top-view orientation and board pad coordinates must be reconciled together. No SW21 changes were made. References: [Omron B3F documentation](https://omronfs.omron.com/zh_CN/ecb/products/pdf/A070-E1-CN-01.pdf) and [PCBKit B3F-1000 part card](https://pcbkit.io/parts/omron/B3F-1000).

## Fresh local manufacturing export

Regenerated a local factory candidate from the active PCB using `pcbkit factory board.kicad_pcb --json`. No quote request or external upload was made.

- Two copper layers, 1.6 mm board.
- 12 exported files/layers including Gerbers, drills and job file; Gerber ZIP created locally.
- BOM: 112 parts across 81 kinds.
- Placement file: **0 factory placements**. The tool lists 116 through-hole parts for hand soldering; this is not a turnkey assembly package.
- Factory package is blocked by the SW21 land-map error and the four H1–H4 board-only footprints.
- The factory preview still needs inspection. The tool also flags SW21 pin-1 orientation for human review.

The new files are retained in the PCBKit workspace under `audit_20261222_0114/factory/`; they have not been copied into GitHub purchasing or release archives. The generated package is a candidate only, not an order submission.

## Enclosure review

The separate saved enclosure project remains the older PETG build. Its manifest specifies PETG for both printed shells and its saved report records 28/28 checks. The print notes also specify PETG. These results apply only to that old enclosure copy and its board source, not to the newer ASA baseline documented in GitHub.

Do not print the old PETG outputs as the current case. Rebuild the enclosure from the authoritative active board and the current ASA design source, then rerun mechanical checks. Physical fit, insert installation, case strength and thermal behaviour still require testing.

## Procurement update

### Adapter

The board's CUI PJ-102A requires a 5.5 mm OD plug with a 2.0 mm centre bore. The required supply remains regulated 8 V DC, at least 1 A, centre-positive. Current search did not verify a complete compliant adapter SKU and Singapore delivered price. The surfaced 8 V / 2 A products use 5.5 × 2.1 mm plugs and are not approved substitutes. Keep first bring-up on a current-limited bench supply. [PJ-102A data](https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/PJ-102A/275425).

### Keycaps

The confirmed 20 legends remain `0–9, A–F, R, G, S, X`.

- Krome's current individual 1U OEM PBT keycap listing is £9.60 each, explicitly MX-style compatible. Twenty caps imply £192 before shipping; final Singapore delivery price and the full legend proof remain unconfirmed. This is technically the clearest individually specified product, but expensive. [Krome custom 1U keycap](https://www.kromekeycaps.com/collections/cyo-individual-keycaps/products/create-your-own-custom-keycap).
- Thockfactory lists a custom 5-key mixed Cherry-profile macropad set at US$9.99. The listed layout is for a specific 1upkeyboard 1upocarina and does not establish that four sets can be configured as the required 20-key legend set. [Thockfactory listing](https://thockfactory.com/sg/products/custom-keycaps-1upkeyboards-1upocarina-1x).
- A Singapore Carousell custom XDA listing shows S$4.50 for the first key and S$2.80 per additional key, but it is marked Reserved and is not a live purchasing option. [Carousell listing](https://www.carousell.sg/p/custom-keycap-printing-1162107184/).

No keycap option is approved for purchase. A supplier proof confirming all 20 individual 1U MX-cross legends and final delivered price is still required.

### U5 socket

The 18 Dec sourcing note remains current: E-TEC LOP-624-S083-95 is a dimensional match for U5's 0.80 mm drill, but RS Singapore marked the listing unavailable. No Singapore landed quote has been verified. Do not change the drill size or mark U5 procured.

## Records and release disposition

No schematic, PCB, BOM, inventory checklist, supplier order CSV, workbook, enclosure source or release files were changed. No purchase, payment, fabrication submission, external quote request or other irreversible action was made.

The earlier 11 Dec zero-error active-root audit is superseded by this 22 Dec native check. Release status remains **first-prototype candidate only; not production-approved**.

Outstanding risks and gates:
1. Resolve SW21 symbol pins, actual switch orientation and footprint pad positions as one verified correction; rerun native checks.
2. Decide whether to represent H1–H4 as explicit mechanical schematic/BOM items or formally document the board-only exceptions.
3. Inspect the factory Gerber and placement preview after electrical corrections.
4. Rebuild and recheck the ASA enclosure from the authoritative board.
5. Confirm exact adapter and 20-key cap quote/proof.
6. Physically measure U10/heatsink/case temperatures and +5 V ripple at U6 under full display load; complete clocks, UART, keypad and EEPROM timing/readback tests.

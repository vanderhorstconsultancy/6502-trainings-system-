# Rev P engineering follow-up — 16 December 2026, 19:16 SGT

## Scope and source state
- Reopened PCBKit project `pvooy7m2oxmlqdp6v`, the active **Single Board Rev P** project.
- Re-read GitHub `main` status before this audit; observed latest commit `fae9bfc76a62b6601a3851ff2579ce0541d9cb62`.
- Explicitly checked the active root files `board.kicad_sch` and `board.kicad_pcb`; no electrical design files were edited.

## Fresh KiCad checks
- `board.kicad_sch`: syntax clean; KiCad ERC reports **no violations**.
- `board.kicad_pcb`: syntax clean; KiCad DRC reports **no violations and nothing unconnected**.
- PCBKit's schematic/PCB comparison reports exactly four PCB-only footprints: H1 (6,194), H2 (229,194), H3 (6,6), H4 (229,6) mm. These are the four intended mechanical mounting holes. Electrical DRC is clean; the full cross-file comparator still reports these intentional mechanical-only differences. Do not describe the comparator as fully clean.

## Fresh enclosure check
Explicitly selected `board.kicad_pcb` (the project contains many archived/alternate boards).
- **ALL 36 mechanical checks pass.**
- Board: 240.0 × 200.0 × 1.6 mm.
- ASA base: 245.7 × 205.7 × 14.1 mm; top: 250.0 × 210.0 × 40.0 mm. Both fit the stated 256 mm printer envelope and are closed solids.
- 10 placed parts checked against 135 board solids; maximum overlap 0.0000 mm³; no part-to-part overlap.
- Minimum modelled clearance: 2.50 mm between top and Aavid 523002B00000G heatsink.
- Display sightlines DS1–DS8, EEPROM ZIF lever, J3/J4/JP1 access, 1U keypad clearance, barrel plug/cable clearance, reset switch, four M3 inserts/screws and assembly sequence pass.
- CAD result only: printed fit, tolerances, strength, real airflow and thermal performance are not established.

## Procurement evidence update

### Keycaps — stronger candidate, not yet approved
Krome's **Create Your Own Custom Cherry Text Keycap** listing currently states **£3.00 per keycap**, individual 1U by default, in-stock, text customisation and Cherry profile. Twenty would be **£60.00 before shipping/tax/import costs**. Shipping is calculated at checkout. The product page supports selectable row height; the exact profile/row, colour, 20-key legend proof and stem fit to the selected switches still need confirmation. Krome's site currently announces a holiday closure from **18 December 2026 to 4 January 2027**, with orders placed during closure shipping from 4 January.
- Required legend set remains exactly: `0–9, A–F, R, G, S, X` (20 keys); no Shift key and no extra letters.
- Product: https://www.kromekeycaps.com/collections/cyo-individual-keycaps/products/create-your-own-custom-cherry-text-keycap
- Collection/closure notice: https://www.kromekeycaps.com/collections/cyo-individual-keycaps

Do not promote this to the BOM or order list until the supplier's proof confirms all 20 legends, correct 1U row/profile and the actual switch-stem compatibility.

### Power adapter — still HOLD
The active design baseline remains regulated **8 V DC preferred**, **9 V fallback only after thermal/headroom review**, at least 1 A, centre-positive, exact 5.5 mm OD / 2.0 mm ID plug for CUI PJ-102A. The PJ-102A datasheet confirms a 2.0 mm centre pin and 5.5 mm mating plug:
- https://www.micro-processor.sg/parts-file/4c-pj-102a.pdf

Current Singapore RS adapter catalogue results surfaced common 5.5 × 2.1 mm products and no verified exact 8 V / ≥1 A / centre-positive / 5.5 × 2.0 mm combination:
- https://sg.rs-online.com/web/c/power-supplies-transformers/power-supplies/ac-dc-adapters/

Do not substitute a 2.1 mm plug, do not use 12 V, and do not change J1 or its PCB footprint to accommodate an unapproved adapter. No adapter SKU or price is approved.

### U5 DIP-24 socket — still HOLD
Project's latest sourcing status identifies E-TEC LOP-624-S083-95 as the strongest dimensional candidate because its manufacturer drawing specifies a 0.80 mm recommended PCB drill for 24 through-hole contacts at 15.24 mm row spacing / 2.54 mm pitch. No confirmed Singapore stock and landed quotation is available. Preserve the active 0.80 mm drill. Do not buy rejected CNC Tech 245-24-1-06 or SMD/8.89 mm catalogue alternatives.

## Release and purchasing consistency
- No BOM, supplier order CSV, inventory checklist, workbook, schematic, PCB, enclosure source or manufacturing release file was changed: no newly qualified adapter, U5 or final keycap proof justifies procurement promotion.
- Historical project notes report the four active PCBKit workbook copies as byte-identical, but GitHub binary workbook synchronization remains outstanding; associated CSV copies have previously been found divergent. Do not claim the GitHub workbook or all release CSVs are synchronized.
- Do not regenerate or promote a fabrication package from the earlier export until the intentional H1–H4 comparator treatment and factory placement/rotation review are resolved. Prior 46/112 missing JLCPCB/LCSC placement codes are historical until a fresh export is generated.

## Remaining prototype risks
- Modelled thermal and +5 V PDN issues remain open: prior 50 °C still-air model reported U10/L7805ABV board-under-part about 93.2 °C at 1.13 W, and +5 V at MAX7219 U6 peak impedance 3.2 Ω versus 1.64 Ω target. These are simulations, not measurements.
- First article still needs regulator/heatsink/case temperature logging, U6 5 V ripple at full display load, CPU/ACIA clock checks, UART levels, keypad/display operation, EEPROM CE/WE/OE timing and full-image readback, and printed enclosure fit/strength tests.
- Disposition remains **first-prototype engineering candidate only — not approved for manufacture or turnkey assembly**.

No orders, payments, supplier commitments or irreversible external actions were made.

# Rev P scheduled verification — 1 January 2027, 04:18 SGT

## Scope and source state

Reviewed GitHub `main` (pre-run HEAD `0b89ab7366c6dc2b1ef31d349232350d8c60247f`) and the active PCBKit project `pvooy7m2oxmlqdp6v` (Single Board Rev P), using its root `board.kicad_sch`, `board.kicad_pcb`, and `DESIGN.md`. The separate enclosure project `pd3g6keqbojt7i36j` was not treated as the active electrical design.

Active PCBKit source hashes:
- Schematic: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`
- PCB: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`

## Native KiCad 10 checks

- ERC: 0 errors, 23 warnings. The warnings are footprint-link/configuration warnings because the project-local `parts` library is not present in the active CLI configuration; they are not electrical ERC errors.
- DRC: 22 warnings, 0 unconnected pads and 0 footprint errors. The reported warnings are project-local footprint-library configuration warnings; this run did not identify copper/clearance/track errors in the active report.
- These results correct earlier summaries that described J1 as a current hard DRC error. J1 remains a mechanical land-pattern qualification blocker, not a reported KiCad DRC hard error.

## J1 — mechanical qualification still open

J1 is Same Sky PJ-202AH. The active custom footprint uses oval drills 1.6 × 1.0 mm for pads 1/2 and 1.0 × 1.6 mm for pad 3. The manufacturer datasheet (rev 1.05, 24 July 2025) provides a recommended PCB layout and terminal numbering; the active custom land pattern has not yet been proven equivalent to that drawing. Do not alter the footprint by guess. Obtain the manufacturer CAD footprint or physical sample, reconcile slot geometry, copper/mask clearances and pin mapping, then rerun the complete board checks.

Manufacturer datasheet: https://www.sameskydevices.com/product/resource/pj-202ah.pdf
DigiKey Singapore listing: https://www.digikey.sg/en/products/detail/same-sky-formerly-cui-devices/PJ-202AH/408450

## Manufacturing placement reconciliation

Re-exported positions directly from the active `board.kicad_pcb` using KiCad 10:

- Front: 109 placement rows; SHA-256 `4a98c0d099d240b79b279bb62a385f47a3995455df837d3393339d21eb3def0d`
- Back: 3 placement rows (C14, C31, C32); SHA-256 `7dee706e44efe7ad123268949f3aaef1779491cbf3f20e30343cfd93c7ea8ee5`
- Both local CSVs match the fresh KiCad exports byte-for-byte.
- Combined 112 unique placement references exactly match the 112 unique references in `manufacturing/BOM.csv`; no missing, extra or duplicate placement references.

The GitHub `manufacturing/` directory did not contain either placement CSV. Both verified files have now been added to `main`:
- `manufacturing/PICKPLACE_ALL_FRONT.csv`
- `manufacturing/PICKPLACE_ALL_BACK.csv`

These are generic placement exports, not a declaration that factory assembly codes, component sourcing, or rotations have been fully approved.

## Adapter and keycap sourcing screen

- AMPUL AM4262 is a nominal candidate: 8 V DC, 1 A, centre-positive, 5.5 × 2.1 mm, €5.86 excluding VAT, listed in stock on the supplier page checked 1 January 2027. The plug matches the PJ-202AH mating standard. The supplier page does not provide sufficient regulation/ripple evidence or Singapore landed-cost and local safety-compliance evidence. Keep as candidate only; initial bring-up remains on the current-limited 8.0 V bench supply.
  - https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
- Krome Keycaps lists individual 1U OEM-profile PBT custom keycaps compatible with Cherry MX-style switches, with selectable row and colour, at £9.60 each on its current UK product page. Twenty-key arithmetic is £192 before Singapore shipping/import costs. A mock-up/proof is needed for the exact 20 legends and stem/row fit; custom designs are non-returnable. Do not purchase before proof and landed quote.
  - https://www.kromekeycaps.com/collections/cyo-individual-keycaps/products/create-your-own-custom-keycap

## Enclosure and release disposition

The active electrical design notes describe an ASA enclosure and retain the modelled U10 thermal risk and need for physical full-load temperature/ripple measurements. The separate PCBKit enclosure project still records an older PETG artefact with a 91.8 °C modelled U10 hotspot against an 85 °C model limit. Do not substitute that PETG output for the ASA package or print it. Physical fit, airflow and thermal qualification remain outstanding.

No BOM, procurement addendum, inventory list, order list, workbook, schematic, PCB, Gerbers or enclosure geometry were changed in this run. No orders, payments, supplier contact, factory submission or printing were made.

**Disposition: ENGINEERING CANDIDATE — FABRICATION HOLD.** Open gates: J1 manufacturer land-pattern qualification; project-local KiCad library configuration and clean warning review; U10 thermal and +5 V PDN/physical tests; adapter electrical and Singapore compliance qualification; keycap proof/landed cost; factory code/rotation review; workbook and purchasing-record reconciliation.

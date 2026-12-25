# Rev P scheduled verification — 25 December 2026, 14:15 SGT

**Disposition: HOLD — first-prototype engineering candidate only; not approved for fabrication or production.**

## Starting state reviewed
- GitHub `main` latest commit before this run: `7cb2996fdc51b6d4f6fffc1802267003227ed54c`.
- Read the prior 13:19 audit from GitHub and the current README.
- Read PCBKit status for the active Single Board Rev P project `pvooy7m2oxmlqdp6v` and the enclosure project `pd3g6keqbojt7i36j`.
- Active PCBKit root native check rerun on `board.kicad_sch` and `board.kicad_pcb`: zero errors, four warnings, all four are intentional board-only mounting holes H1–H4. Schematic findings zero. The 69 catalogue/MPN gaps remain separate sourcing coverage warnings, not electrical errors.
- Current PCB and schematic hashes were not changed.

## 3D model recovery — partial progress
Inspected the exact active footprint model references:
- U5: `Package_DIP.3dshapes/DIP-24_W15.24mm_Socket.step`
- R3: `Resistor_THT.3dshapes/R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal.step`
- DS1: project-local `parts.3dshapes/SC56-11EWA_THT.step`
- J1: `Connector_BarrelJack.3dshapes/BarrelJack_Horizontal.step`
- SW1: `Button_Switch_Keyboard.3dshapes/SW_Cherry_MX_1.00u_PCB.step`

Downloaded the two exact official KiCad 3D model assets for U5 and R3 from the KiCad packages3D upstream repository into local `models/` folders. Both downloads completed and were used by KiCad 10's renderer through `KICAD10_3DMODEL_DIR=$PWD/models`. The top-side 3D render completed successfully and visibly shows the U5 DIP-24 socket and R3 axial resistor bodies. This is a real improvement over the prior empty-body render and allows a first visual review of these two components.

The first attempt to fetch J1's model using the guessed generic filename returned HTTP 404; no J1 model was installed. The official KiCad folder listing shows the barrel-jack models use CUI-specific filenames, so the correct J1 model must be identified against the footprint and PJ-102A before use. The guessed Cherry MX model folder was not found in the upstream listing. DS1 has a project-local STEP file in the active project but its successful visibility in the render is not yet established. No footprint model references or PCB source files were changed.

The top render is a visual review aid, not a dimensional collision certification. The generic KiCad U5 model has not yet been independently compared to a physical TruConnect 22-1727 sample; body clearance and socket sample fit remain open. Side rendering was not useful for clearance review due to the camera angle.

## Current public sourcing refresh
- Official Yuzu custom keycap page currently lists US$1.10 per 1u for custom sets below 45u; 20 keys therefore indicate US$22 base. The custom process includes a photo for approval before dispatch. The current page does not itself specify the user's final KAM artwork proof or exact delivered checkout total. Source: https://yuzukeycaps.com/custom-keycaps
- Yuzu shipping page currently states US$15 to most destinations and gives Singapore delivery as usually under a week after dispatch; exact shipping is calculated at checkout. Indicative total US$37 before any checkout/import charges, not a final landed quote. Source: https://yuzukeycaps.com/guides/orders/shipping
- Element14 Singapore still lists exact Kingbright SC56-11EWA at 430 stock; 1+ S$2.8885 inc GST, 10+ S$2.3653 inc GST. Eight at the 1+ price would be S$23.108 before delivery; ten at the 10+ price would be S$23.653 before delivery. Source: https://sg.element14.com/kingbright/sc56-11ewa/display-seven-segment-19-05mm/dp/1142441
- DigiKey Singapore listing for the same SC56-11EWA reports 9,748 stock and S$3.9458 including VAT at qty 1. Source: https://www.digikey.sg/en/products/detail/kingbright/SC56-11EWA/2163728
- No exact compliant adapter was found in this refresh. Required spec remains regulated 8 V DC, at least 1 A, centre-positive, 5.5 mm OD × 2.00 mm ID for CUI PJ-102A. A 2.1 mm plug remains rejected.

## Manufacturing and enclosure
- The stale root `manufacturing/PICKPLACE_ALL_FRONT.csv` and BOM remain unpromoted; the 116-row through-hole candidate still requires visual review and H1–H4 mechanical record treatment.
- The enclosure project still has a PCB hash different from the active board. `build123d` is present but OCP and CadQuery are absent in that sandbox. No current-board STEP/STL/GLB was generated.
- No BOM quantities, order quantities, inventory, workbook, Gerbers, placement files or enclosure outputs were changed.

## Next gates
1. Identify correct official J1 and Cherry MX 3D models and confirm DS1 model visibility.
2. Compare U5 model envelope against the TruConnect 22-1727 drawing and, ultimately, a physical sample.
3. Review all 116 placement rows and separately classify H1–H4.
4. Qualify the exact 8 V adapter.
5. Complete Yuzu KAM artwork and installed case clearance.
6. Rebase enclosure to the current PCB and repeat mechanical/thermal checks.
7. Reconcile procurement workbook and order lists only after supplier/quantity facts are verified.

No orders, payments or fabrication submissions. **Release remains HOLD.**

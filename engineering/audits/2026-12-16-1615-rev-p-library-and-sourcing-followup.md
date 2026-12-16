# Rev P follow-up — KiCad library configuration and sourcing recheck
Date: 2026-12-16 16:15 SGT

## Baseline
Reviewed GitHub main at a7c84ce6de0f7ccd850523a25f73ecc97a3023fe and PCBKit project pvooy7m2oxmlqdp6v (Single Board Rev P). Active project files remain board.kicad_pcb (Dec 8 09:17) and board.kicad_sch (Dec 8 04:20). No design files changed.

## KiCad library configuration — correction to previous diagnosis
The active project folder contains both fp-lib-table and sym-lib-table. Both define nickname `parts` using project-relative URIs:
- fp-lib-table: ${KIPRJMOD}/parts.pretty (17 custom footprint modules found)
- sym-lib-table: ${KIPRJMOD}/parts.kicad_sym (file exists)
Therefore the prior description that the local library tables were absent/unconfigured is inaccurate. The files and nickname definitions are present. However, a fresh independent `kicad-cli pcb drc board.kicad_pcb` attempt exceeded the 20-second execution limit before producing a report. No fresh DRC/ ERC sign-off is claimed. PCBKit's check endpoint failed internally on this run. The actual reason CLI did not resolve the nickname is not established; investigate its project/config invocation and path context rather than recreating library tables blindly.

## Enclosure
A new explicit check against board.kicad_pcb was started. PCBKit returned “still being built” on repeated polls; no final result was available during this run. The last completed result remains the 36/36 pass documented in 2026-12-16-1520-rev-p-enclosure-and-cli-recheck.md. Do not present the current run as a new pass.

## Sourcing — current public listing recheck
### Krome keycaps
The exact Krome “Create Your Own Custom Cherry Text Keycap” page currently lists £3.00 each, 1U, Cherry profile, PBT, UV-printed custom text, and row choice R1–R4. Twenty pieces calculate to £60 before shipping. The seller page says shipping is calculated at checkout; international delivery is estimated at 10–14 days after dispatch. Custom artwork is not returnable once produced, so require the 20-key proof before authorisation.
Source: https://www.kromekeycaps.com/collections/cyo-individual-keycaps/products/create-your-own-custom-cherry-text-keycap
The current collection page lists some other variants at £3.60, and the full OEM builder at £9.60. Those are distinct products; do not conflate their prices with the £3 Cherry text-cap listing.
Sources: https://www.kromekeycaps.com/collections/cyo-individual-keycaps ; https://www.kromekeycaps.com/collections/cyo-individual-keycaps/products/create-your-own-custom-keycap
Required legends remain exactly: 0 1 2 3 / 4 5 6 7 / 8 9 A B / C D E F / R G S X. No Shift key and no extra letters. Profile must be checked against the switch/plate/case geometry; MX-style stem compatibility is stated by seller but actual fit remains untested.
### U5 DIP-24 socket
E-TEC LOP-624-S083-95 catalogue gives 24-pin, 2.54 mm pitch, 15.24 mm row spacing, low profile. Enrgtech lists 18 pieces per tube at £5.05 each (£90.90 ex VAT) and pre-order/lead-time enquiry. The catalogue does not, in the retrieved extract, establish the exact tail diameter/tolerance required for this board. Do not assume 0.8 mm drill compatibility from series-level descriptions alone; request the exact drawing or written manufacturer confirmation. The 18-piece minimum is not economical for one prototype.
Sources: https://www.e-tec.cn/documents/catalogs/IC-10.pdf ; https://www.enrgtech.co.uk/product/dil-sockets/ET14136318/LOP-624-S083-95
### Adapter
No qualifying 8 V, >=1 A, regulated, centre-positive adapter with exact 5.5 x 2.0 mm plug and verifiable Singapore compliance was established in this run. Retain CUI PJ-102A and its existing PCB holes; do not treat 5.5 x 2.1 mm plugs as approved. No adapter was adopted.

## Release and purchasing discipline
Project release folder includes PCB fabrication ZIPs, enclosure STEP/STL/3MF and reinforced case ZIPs, plus multiple purchasing workbooks. No file was regenerated or overwritten because the authoritative source/release equivalence has not been established. The current keycap listing supports a £60 material subtotal for 20, not a landed price. No supplier contact, purchase, payment, or irreversible action occurred.

## Next actions / prototype holds
1. Diagnose why CLI invocation fails to resolve project nickname despite existing project tables and library targets; run KiCad in the correct project context with configured project-local tables and obtain fresh ERC/DRC outputs.
2. Poll the active-board enclosure build to completion; record final result, not intermediate status.
3. Obtain written exact U5 socket tail diameter/tolerance and a practical one-piece source.
4. Obtain a matching 5.5 x 2.0 mm, regulated 8 V DC, >=1 A, centre-positive adapter with verifiable Singapore compliance. If using another voltage, recalculate 7805 thermal dissipation first.
5. Request/approve exact 20-key proof and Singapore shipping quote before custom production.
6. Resolve remaining 46/112 factory placement codes and reconcile manufacturing packages/workbooks before refreshing order files.
7. Physical prototype tests remain required: regulator temperature, +5 V ripple, 1 MHz clock, enclosure fit/strength and connector/cable access.

**Disposition: engineering candidate only; not approved for manufacture.**
# Rev P engineering and sourcing audit — 16 Dec 2026, 06:20 SGT

## Scope and source state
- Reconfirmed the repository is public, default branch `main`; latest observed HEAD before this audit was `aa96690782314f1c16fd7a3c85397313be1e0a94` (15 Dec 2026 21:18 UTC).
- Re-read `REV_P_STATUS.md`, `README.md`, `documentation/ASSEMBLY_CHECKLIST.md`, and `documentation/ASSEMBLY_SCOPE_2026-12-12.md` from main. The current README and assembly checklist consistently state regulated 8 V DC preferred, 9 V fallback only after headroom/thermal review, at least 1 A, centre-positive, exact 5.5 x 2.0 mm plug for CUI PJ-102A; no 12 V or 2.1/2.5 mm substitution.
- PCBKit inventory confirms active project `pvooy7m2oxmlqdp6v`, “6502 Hexadecimal Microcomputer Trainer — Single Board Rev P”. It contains 148 board files, so checks must explicitly select root `board.kicad_sch` and `board.kicad_pcb`, not archived trials.
- PCBKit sandbox returned “Your computer went away” on this run. Therefore no fresh ERC/DRC, heat/PDN, enclosure check, source hashes, or manufacturing export is claimed. The most recent detailed checks remain historical: 0 ERC violations, 0 DRC violations/unconnected pads, with four intentional PCB-only mounting holes H1–H4 reported by cross-file comparator; enclosure 36/36 CAD checks; thermal and PDN simulations still flag U10 and +5 V at U6.

## New sourcing evidence

### U5 DIP-24 wide socket
- E-TEC `LOP-624-S083-95` is now supported by the manufacturer's LOP/SLP datasheet: 24 contacts, 15.24 mm row spacing, 2.54 mm pitch, through-hole, and recommended PCB drill Ø0.8 mm. This matches the active U5 nominal footprint drill and geometry. Manufacturer source: https://www.e-tec.com/v5/documents/pdfs/precision-ic-socket/IC_DIP%20sockets%20-%20LOP-SLP%20-%20low%20profile.pdf
- Procurement remains blocked: Enrgtech listing shows pre-order, tube quantity 18, £5.05 each ex VAT (£90.90 minimum), ships in about two weeks; no one-piece quantity. https://www.enrgtech.co.uk/product/dil-sockets/ET14136318/LOP-624-S083-95
- RS Singapore lists the same MPN as currently unavailable and says it may be removed from range. https://sg.rs-online.com/web/p/dil-sockets/6154967
- Disposition: preferred technically dimension-matched candidate, not an economical one-piece procurement solution. Keep U5 on HOLD; do not promote into BOM/order lists until owner accepts MOQ/landed cost or a one-piece source is verified. No drill change.

### Keycaps
- Krome Keycaps product page explicitly offers individual 1U PBT OEM-profile caps, Cherry MX-style switch compatibility, row selection R1–R4, and custom UV-printed legends; page price £9.60 each, shipping calculated at checkout. 20-key arithmetic is £192 before shipping/tax. https://www.kromekeycaps.com/collections/cyo-individual-keycaps/products/create-your-own-custom-keycap
- This is the strongest explicit mechanical match found, but still requires a twenty-key preview proving exact legends, colour/profile/row choices, confirmation of the actual switch cross fit, and Singapore delivered cost. Expensive; do not promote to an approved BOM price.
- Yuzu remains cheaper at $1.10/unit below 45u (20u arithmetic $22), but its public page does not explicitly establish Cherry-MX cross geometry or Singapore landed cost. https://yuzukeycaps.com/custom-keycaps
- Growerks advertises 2D-printed caps from S$1–2 each but is a quote lead only; exact MX stem, keycap shell/fit and legend proof are unconfirmed. https://growerks.com.sg/custom-clickers-keycaps-singapore/
- Required legend set remains exactly twenty 1U keys: 0–9, A–F, R, G, S, X. No Shift key and no extra legends.

### Adapter
- No newly qualified adapter found. Retain active specification: regulated 8 V DC preferred, 9 V only as fallback after headroom/thermal review, >=1 A, centre-positive, exact 5.5 mm OD x 2.0 mm ID plug for CUI PJ-102A. No 2.1/2.5 mm substitute and no 12 V.
- Do not change adapter BOM until exact output voltage, current, polarity, barrel dimensions and Singapore controlled-goods compliance are evidenced for one SKU.

## Consistency and release
- No PCB, schematic, enclosure, BOM, CSV, inventory, workbook, assembly scope or release package was changed. No component is promoted because the new U5 source has an MOQ problem and Krome's cost/proof is outstanding.
- Existing documentation is internally consistent on the adapter requirement in the files fetched this run. PCBKit's project-local `DESIGN.md` was not retrievable through the GitHub root path; do not infer its current contents from stale historical lines.
- Outstanding: fresh PCBKit check and enclosure check after sandbox recovers; U5 one-piece source/owner MOQ decision; exact adapter; keycap proof and landed quote; 46/112 factory placement codes; placement/rotation review; verify manufacturing Gerber/BOM/position package revision; physical thermal, U6 ripple, EEPROM timing/readback, clock/UART/keypad/display and printed-case tests.
- Disposition: first-prototype engineering candidate only; not manufacturing-approved. No orders, payments, supplier contact, PCB changes, export or print jobs.

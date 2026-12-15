# Rev P engineering and sourcing audit — 15 Dec 2026, 21:16 SGT

## Baseline reviewed
- GitHub main HEAD before this audit: e4a95f54b92fa2cfcf1320d57d91310e05e01856.
- Active PCBKit project: pvooy7m2oxmlqdp6v, “6502 Hexadecimal Microcomputer Trainer — Single Board Rev P”.
- Re-read REV_P_STATUS.md and README.md before work. The current requirement recorded there is regulated 8 V DC preferred, 9 V fallback only after thermal/headroom review, at least 1 A, centre-positive, exact 5.5 mm OD / 2.0 mm ID plug for CUI PJ-102A. Do not use 12 V. The active design is an L7805ABV linear-regulator path.
- The repository path DESIGN.md at root does not exist (404); the design note is stored in the compressed hardware source package. No assumption was made from the missing root path.

## Fresh PCBKit checks
- Full PCBKit check call failed internally; therefore no fresh ERC/DRC result is claimed in this run.
- Active root enclosure check against board.kicad_pcb completed: ALL 36 CHECKS PASS. Board 240.0 x 200.0 mm, 1.6 mm thick; mounting holes at (6,6), (229,6), (6,194), (229,194) mm, 3.2 mm diameter.
- ASA base: one closed solid, 245.7 x 205.7 x 14.1 mm; ASA top: one closed solid, 250.0 x 210.0 x 40.0 mm. Both fit 256 x 256 x 256 mm printer envelope. 135 PCB solids, zero modelled overlaps. Minimum roof-to-Aavid 523002B00000G gap 2.50 mm. Keycap envelope check retains 1 mm clearance around standard 18 mm 1U caps. ZIF lever, all eight display sightlines, J3/J4/JP1, barrel plug access, reset switch, and four M3 heat-set inserts/screws pass CAD checks. This is CAD only; printed tolerances, strength, fit and airflow remain untested.
- Fresh heat analysis: U10/ST L7805ABV board-under-part 93.2 C in 50 C still-air scenario, 1.13 W dissipation, above 85 C model reference. Model says heatsink warmest outer surface about 93 C. Junction temperature is higher than board temperature. Keep thermal OPEN.
- Fresh PDN analysis: +5 V at U6/MAX7219 peaks 3.2 ohm at 37.6 MHz vs 1.64 ohm target (1.9x); modelled 152 mA step implies 487 mV. C29 loop 4.6 nH, resonance about 50 MHz; several logic IC decouplers are 8.39–28.4 mm away. Keep PDN OPEN. These are simulations, not bench measurements.

## New keycap sourcing
- Krome Keycaps LTD publishes individual custom 1U PBT keycaps with UV-printed text/artwork, Cherry MX-style cross compatibility, selectable OEM or Cherry profile rows R1–R4, and no full-set minimum. The UK product page currently shows £9.60 per key; the US page shows US$11.00 per key. Currency/region price differs, shipping is extra, and customs/landed Singapore price is unknown. At the UK displayed rate, 20 keys would arithmetically be £192 before shipping/tax; this is not a quote. Product is technically the clearest specification match found so far for individual 1U MX-compatible legends, but expensive and still requires artwork proof.
- Links: https://www.kromekeycaps.com/collections/cyo-individual-keycaps/products/create-your-own-custom-keycap (UK); https://www.kromekeycaps.com/en-us/products/create-your-own-custom-keycap (US).
- Exact legend set remains 0–9, A–F, R, G, S, X: twenty single-legend 1U keys, no Shift key, no extra legends.
- Thockfactory NK20 at S$18.99 is NOT qualified: its published Mixed/Cherry 20-key map contains 2U keys and other mixed sizes, not twenty 1U caps. Do not use unless seller confirms a fully 1U variant and MX cross-stem compatibility.
- No keycap candidate promoted into the purchasing BOM.

## Adapter sourcing
- A Singapore listing for WarehouseSG HND058 “8.4V 1A” is S$10, marked sold out and “EXPORT USE ONLY!! (Non Safety Mark)”. Listing does not establish the required 5.5 x 2.0 mm plug or centre-positive polarity. Reject for this prototype; not an approved adapter.
- Link: https://warehousesg.com/products/power-adapter-8-4v1a-non-safety-mark
- No qualified adapter SKU found. Keep exact requirement unchanged; do not substitute 2.1/2.5 mm plugs or 12 V.

## U5 socket
- Fresh parts-library search still returned nominal DIP-24 / 15.24 mm candidates CONNFLY C72120, XFCN C2874015, XKB C2684765 and others. Earlier actual-footprint inspection rejected the relevant candidates as SMD / 8.89 mm geometry despite misleading catalogue metadata. ARIES 24-6554-11 remains the only identified through-hole 15.24 mm ZIF candidate, but termination-post diameter and compatibility with the existing 0.80 mm finished drill are not verified. U5 remains HOLD; do not enlarge the drill or buy an unqualified socket.

## Purchasing and release consistency
- No BOM, order CSV, inventory checklist or workbook changed: no newly found supplier item passed all mechanical/electrical qualification gates.
- GitHub binary workbook synchronization remains outstanding; prior local four-copy SHA-256 is historical evidence only and was not rechecked in this run.
- Factory placement codes: prior status records 46 of 112 missing; placement/rotation review still open. No new fabrication export generated.
- No order, payment, supplier contact, PCB modification or print job.

## Disposition
Engineering candidate for a first prototype only; not manufacturing-approved or production-ready. Open risks: U10 thermal margin, +5 V PDN/ripple, U5 ZIF post/drill fit, exact adapter, final keycap artwork/landed cost, 46 missing factory codes, placement/rotation review, and physical electrical/thermal/enclosure tests.

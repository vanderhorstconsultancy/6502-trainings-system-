# Rev P scheduled verification — 24 December 2026, 05:11 SGT

## Baseline and active source
- Re-read GitHub `main`; latest observed pre-update commit: `8ebbd286c0e73e9e30222d7a9695950e989ad28d`.
- Reopened the authoritative PCBKit project `pvooy7m2oxmlqdp6v`, “6502 Hexadecimal Microcomputer Trainer — Single Board Rev P”.
- Active root SHA-256: PCB `4eaaace22a321bbe30ee69dd5a4a62bd7e5b4d2112c8d7f6041a17a2cf00e99c`; schematic `05e2f122ebe6eba134ada10c132b145ec6fd07dd3119cbcad928a12cb5b5fd5b`; project `09baea276ff0b1b6ddcf11efdf7227b40e87f8d51f1f4787b139eaab7e4c3513`.

## Fresh native and KiCad checks
- Ran `pcbkit check board.kicad_sch board.kicad_pcb --json --all`: **0 errors, 4 warnings**. All four warnings are the board-only mechanical mounting footprints H1–H4, intentionally absent from the electrical schematic.
- KiCad CLI version: **10.0.9**.
- Ran KiCad DRC and ERC against the active root files. DRC has **22 warnings**, all custom `parts` footprint-library configuration warnings; **0 unconnected pads** and **0 footprint errors**. ERC has **23 warnings**, all custom `parts` footprint-link configuration warnings; **0 errors**. These are not clean portable-workstation sign-offs; the library registration/configuration still needs to be packaged.
- Inspected the active PCB project settings: global minimum clearance is 0.25 mm and all eight configured net classes are set to 0.25 mm. Preserve this requirement.
- Independently loaded the active PCB with KiCad's Python API and enumerated SW21 pads: pad 1 = RESET_N, pad 2 = GND, pad 3 = RESET_N, pad 4 = GND. The four-pad external wired momentary-reset arrangement is intact.
- The schematic check separately lists many MPN/LCSC records absent from PCBKit's local parts set (passives, displays, switches, ICs, oscillators and connectors). This is a sourcing/library qualification gap, not an ERC error. It prevents claiming a turnkey assembly-qualified parts library.

## Public sourcing checked on this run
- Element14 Singapore's live listing for exact Kingbright SC56-11EWA reports 430 in stock and a 9-week manufacturer lead time. The price table shows S$2.650 ex-GST at quantity 1 and S$2.170 ex-GST at quantity 10; the displayed GST-inclusive values are S$2.8885 and S$2.3653 respectively. Planning totals before delivery: 8 at the single-unit tier = **S$23.108 incl. GST**; 10 at the quantity-10 tier = **S$23.653 incl. GST**. Stock and price are unreserved public snapshots. Same-MPN DigiKey Singapore listing is a secondary alternative; no MPN substitution is proposed.
- Yuzu's current custom-keycap page prices sets below 45U at US$1.10 per 1U; 20 custom 1U caps = **US$22 base**. Its current shipping page says US$15 to most destinations, but exact Singapore shipping is country/checkout-dependent; do not record US$37 as a confirmed delivered price. Custom production takes up to 9 working days and a photo proof is sent for approval before shipping. KAM remains the preferred profile candidate, but exact legends, MX stem fit, physical roof/adjacent-key clearance and final checkout cost remain unapproved.
- No exact regulated 8 V DC, >=1 A, centre-positive supply with 5.5 mm OD x 2.00 mm ID plug was established. Do not substitute 2.1 mm or 2.5 mm plugs for the CUI PJ-102A. Continue current-limited 8.0 V bench-supply bring-up.

## Enclosure and manufacturing
- The recorded enclosure PCB SHA-256 `dff3cb57e2b802e8406860777159d956a0a90a91e26515cee066771a7b2f798f` still differs from the active PCB hash above. Existing STEP/STL and geometry results are not qualified against the current active board. No fresh enclosure rebuild was run; the prior case environment lacked OCP/CadQuery.
- The latest recorded factory package remains blocked: H1–H4 absent from schematic-derived BOM; 74 of 116 placement entries need visual review; 47 references lack factory/LCSC codes; R3 and DS1–DS8 had zero stock in the local factory availability check. SW21 orientation/pin-1 direction still needs factory-preview confirmation. Do not use that temporary audit package as released manufacturing data.
- No electrical source, BOM quantity, order list, inventory checklist, workbook, enclosure output or released Gerber was changed in this run.

## Next gates
1. Package and register the custom KiCad libraries, then rerun DRC/ERC in a clean configuration.
2. Resolve H1–H4 mechanical-only BOM representation without inventing electrical schematic parts.
3. Review all flagged placements and verify SW21 in the factory preview.
4. Qualify zero-stock / no-code components for hand assembly or a verified alternate.
5. Rebase and rebuild the enclosure against the active PCB hash with a reproducible CAD dependency manifest.
6. Confirm KAM artwork and physical fit; find an exact adapter or retain bench supply for prototype bring-up.
7. Reconcile workbook, BOM, order and inventory artefacts only after those qualifications.

**Disposition: HOLD — first-prototype engineering candidate only; not approved for fabrication or production.** No orders, payments, quote uploads, fabrication submissions or paid print jobs.

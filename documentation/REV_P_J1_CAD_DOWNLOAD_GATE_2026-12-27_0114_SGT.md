# Rev P J1 CAD download gate — 27 December 2026, 01:14 SGT

## Baseline reviewed
- GitHub repository: `vanderhorstconsultancy/6502-trainings-system-`, branch `main`.
- Latest commit before this note: `362e77f161230eb7ce8e3a6d230443639fa5469d` (confirmed by GitHub commit search).
- Authoritative PCBKit project: `pvooy7m2oxmlqdp6v`, “6502 Hexadecimal Microcomputer Trainer — Single Board Rev P”.
- PCB SHA-256 unchanged: `b3192b4f94b8a2668e24fae9b9d55e2ff1f2d84f5d1ee61320d606884d0c42d1`.
- Schematic SHA-256 unchanged: `bf033066faba014465c290d1facb69e90345a60f03bc9e676d98d172c6c877a8`.

## J1 evidence and unresolved mechanical point
- Active J1 is Same Sky PJ-202AH, at (225.0, 175.0) mm, rotation 180°, footprint `BarrelJack_Pin2mm_PJ-202AH`.
- Actual board pads: 1 and 2 use 2.6 × 2.0 mm lands with 1.6 × 1.0 mm oval drills; pad 3 uses a 2.0 × 2.6 mm land with a 1.0 × 1.6 mm oval drill.
- Same Sky datasheet revision 1.05, dated 24 July 2025, page 2, publishes the recommended PCB layout and terminal numbering/centre relationships. It does not provide an explicit machine-readable drill/slot size in the retrieved drawing/text. Centre alignment is not sufficient to approve plated-slot geometry.
- Official manufacturer CAD page was fetched directly. It exposes KiCad V4 and KiCad V6+ choices, but its download is gated by an explicit CAD terms checkbox and invisible Google reCAPTCHA token before the POST to `/PCBFootprint/DownloadFile`. The automated sandbox cannot legitimately complete that user-facing CAPTCHA/terms flow. No attempt was made to bypass it. The archive was not obtained.
- Third-party SnapMagic/SnapEDA listing advertises CAD formats, but the page says its symbol/footprint were not created by SnapMagic and is not a substitute for the manufacturer's CAD or physical sample.
- Therefore: retain the existing J1 footprint; do not enlarge slots or change lands based on a third-party library guess. Obtain the official CAD through a human browser session or qualify a physical PJ-202AH sample before changing the footprint.

## Current public sourcing snapshot
- JLCPCB lists exact PJ-202AH as C7435395, plugin / wave-soldering part, US$1.306 at quantity 1, 136 listed in stock and 107 available order quantity on the retrieved page. These are unreserved listing values; assembly still needs project-specific factory preview.
- DigiKey Singapore search result identifies exact MPN PJ-202AH / CP-202AH-ND and a 17-week standard lead time. The retrieved Singapore page did not expose a current SGD unit price in this check, so do not carry forward an older price as freshly verified.
- Manufacturer datasheet specifies 5 A, 24 V, 2.0 mm centre pin, right-angle through-hole kinked pins, and 5.5 mm OD / 2.0 mm actual ID jack geometry. Use the 5.5 × 2.1 mm plug class only as the distributor mating designation; confirm actual plug fit on a sample.

## Active checks and disposition
- This run verified source hashes and inspected J1 directly with KiCad's PCB geometry API. No electrical or mechanical design files were changed.
- The previously recorded KiCad CLI baseline remains 0 DRC errors, 0 unconnected pads, 0 footprint errors with 22 local parts-library warnings; ERC 0 errors with 23 local library warnings. PCBKit baseline remains 0 semantic errors and four intentional H1–H4 warnings; 68 local parts-set coverage notices remain, with Y2 lacking MPN. No new full DRC/ERC run was represented as completed in this run.
- The separate enclosure remains unsynchronised to the active PCB; its existing STEP/GLB/3MF outputs remain unqualified. The canonical purchasing workbook has not been reconciled. Adapter electrical qualification and keycap artwork/fit remain open.
- **Disposition: FABRICATION HOLD — first-prototype candidate only.** No PCB, schematic, footprint, BOM, quantities, order list, workbook, inventory, enclosure, Gerber, or pick-and-place data changed. No orders, payments, manufacturing uploads, or printing were made.

## Next safe actions
1. In a normal browser session, open the official Same Sky PCB footprint page, select KiCad V6+, review/accept its CAD terms and complete its CAPTCHA to obtain the manufacturer archive; then compare pad centres, slot sizes, lands and courtyard to the active J1 footprint.
2. If the archive cannot be obtained, inspect a physical PJ-202AH sample and measure all terminal pins/slots before editing.
3. Continue the independent workbook/BOM reconciliation and enclosure rebase; do not infer either is complete from the J1 finding.

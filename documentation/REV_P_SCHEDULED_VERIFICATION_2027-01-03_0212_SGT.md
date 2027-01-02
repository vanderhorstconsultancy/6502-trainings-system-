# Rev P scheduled verification — 3 January 2027, 02:12 SGT

## Verified source and electrical state

- Reopened the authoritative PCBKit Single Board Rev P project `pvooy7m2oxmlqdp6v` and checked the active root files before editing.
- Active source SHA-256 after the metadata-only correction: schematic `677f061dd71de24e059740697b6fc31c842264615fec8faa1642688547f4b78f`; PCB `71482f6c39ab047b5a683c5b355a1f320f7d941f4ea55b6fe6442945485a277c`.
- PCBKit native check: 0 errors / 2 existing warnings. No nets, pads, footprint geometry, copper or placement coordinates changed. The two existing warnings remain the U8/C17 bypass and footprint-set comparison items. The previously documented 400 mA initial bench ceiling is unchanged; copper solver results remain modelled, not physical qualification.

## C1 factory mapping correction

- The active schematic and PCB both contained LCSC C106522 for C1 while the canonical BOM specified Panasonic EEU-FR1E681. The factory checker identified C106522 as a different MPN, ERF1EM681G16OT, and blocked the package.
- Removed the incorrect C106522 value from both C1 source representations. Preserved the actual C1 MPN, Panasonic manufacturer, DigiKey supplier, P14422-ND supplier part number and URL. No electrical net or physical design data changed.
- The canonical manufacturing BOM and workbook already carried the correct Panasonic MPN and DigiKey supplier; neither needed a data change. Canonical workbook remains seven sheets; current local SHA-256 is `0e3e2a03e8c3ff8d7d9ee673e1067d1fe7c72d8528c9eda9dcd0edb4d5b01b9f`.

## Factory package regenerated locally

- Ran `pcbkit factory board.kicad_pcb --through-hole --json`. The regenerated package reports no factory blocks and no made-file faults. C1 now has a blank LCSC field instead of the wrong factory number.
- Factory BOM: 112 references across 81 grouped lines.
- Placement CSV: 112 rows. 65 top-side and 1 bottom-side placements are in the factory fitted count; 43 placements are oriented according to factory footprints and 69 still require factory-preview inspection.
- 46 references have no factory number. Nine catalogue entries are zero-stock: R3 (C1371014) and DS1–DS8 (C6671987). These are not solved by the C1 correction.
- Gerber ZIP has 12 members and passes ZIP integrity testing. The factory status command reports the package current against the new source hashes.
- No JLCPCB quote/upload or manufacturing submission was made. The preview remains unreviewed; do not treat the package as PCBA-ready.

## C1 exact-MPN sourcing snapshot

The specified Panasonic EEU-FR1E681 is publicly listed by:
- DigiKey Singapore: S$1.58 each ex-GST, 2,341 shown in stock, 37-week manufacturer standard lead time.
- element14 Singapore: S$1.52 each ex-GST, 3,217 shown in stock, 32-week manufacturer standard lead time.

These are listing snapshots, not checkout quotes or reserved stock. The existing DigiKey supplier identity in the canonical BOM was retained; element14 is a comparison source only.

Sources:
- https://www.digikey.sg/en/products/detail/panasonic-industry/EEU-FR1E681/2433556
- https://sg.element14.com/panasonic/eeufr1e681/cap-680-f-25v-20/dp/2508127

## Other current sourcing status

- AMPUL AM4262 remains nominally compatible: 8 V DC, 1 A, centre-positive, 5.5 × 2.1 mm, listed at €5.86 ex-VAT and in stock. Ripple, loaded regulation, safety/compliance evidence and Singapore landed cost remain unqualified. Source: https://ampul.eu/en/plug-in-power-adapters/3857-power-supply-socket-8v-1a-55x21mm
- Yuzu custom keycaps: US$1.10 per 1U below 45U, so 20 keys = US$22 base; shipping is US$15 to most destinations, Singapore typically under a week after dispatch. Production takes up to nine working days with photo approval. Exact legends, installed fit and Singapore checkout/import charges remain open. Sources: https://yuzukeycaps.com/custom-keycaps and https://yuzukeycaps.com/guides/orders/shipping

## Release boundary

No BOM quantity, ownership status, inventory count, order quantity or workbook cell was changed. The C1 metadata correction removes an incorrect factory code; it does not replace the canonical MPN or supplier. Remaining gates include 46 no-code parts, nine zero-stock catalogue entries, 69 factory placement previews, C17/U8 bypass review, adapter electrical qualification, keycap artwork/fit, enclosure thermal/physical qualification, and proof that the complete prototype remains below S$250.

**Disposition: BARE-BOARD PROTOTYPE CANDIDATE — PCBA AND ENCLOSURE HOLD.** No purchases, payments, supplier contact, quote upload, factory submission or printing.

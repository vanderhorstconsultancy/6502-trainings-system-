# Current source-of-truth notice — 1 January 2027

The authoritative J1-fixed Rev P design is in PCBKit project pvooy7m2oxmlqdp6v. The historical multipart archive under hardware/kicad/source is pre-J1-repair and must not be used for current fabrication. The current board source and complete order package are temporarily downloadable from PCBKit; see manufacturing/GERBER_DOWNLOAD.txt. The current bare-board Gerber ZIP SHA-256 is 736e5847e86daae1fd33af146ae01dc74176d914f1efdfcbffc7d0061230891a. Earlier manifest entries below describe historical snapshots unless explicitly dated 1 January 2027.

---

# Rev P package manifest — 7 December 2026

Source of truth: root board.kicad_pcb and board.kicad_sch in the PCBKit project pvooy7m2oxmlqdp6v.

This package contains the same-revision KiCad source, current schematic PDF, Gerber/drill ZIP, PCB-derived BOM, sourcing workbook and CSVs, 32 KiB ROM binary/Intel HEX (byte-for-byte verified), BIOS/monitor/MS BASIC source/build/test files, and the 3D-checked enclosure STL/3MF/STEP outputs.

The Gerber package is for a single first-article prototype after factory-preview inspection. It is not a production-qualified release. See 07_reports/REV_P_AUDIT_2026-12-07.md for DRC/ERC warnings, power/thermal/PDN analysis and remaining validation tasks.

SHA256 checksums for the key ordering artifacts are in SHA256SUMS.txt.
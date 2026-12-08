# Rev P ASA case package — 8 December 2026

Generated from the active `board.kicad_pcb` in PCBKit project `pvooy7m2oxmlqdp6v`; the current rebuild reports **36 checks passed, 0 failed**.

- `base.stl`, `top.stl`: print-ready FDM meshes, oriented for printing.
- `plate-1.3mf`, `plate-2.3mf`: separate print plates.
- `base.step`, `top.step`: CAD solids for a print service or inspection.
- `manifest.json`, `report.json`, `build.json`: dimensions, material, hardware and mechanical check results.

Material: ASA. Printer envelope: 256 × 256 × 256 mm. Base: 245.8 × 205.8 × 14.1 mm. Top: 249.4 × 209.4 × 40.0 mm. The 2.50 mm roof-to-heatsink clearance is accepted by the user for the first prototype. Verify the actual heatsink and mounting hardware before assembly. Hardware: 4 × M3 × 5.7 mm heat-set inserts and 4 × M3 × 8 mm button-head screws.

GitHub backup: the complete case ZIP is stored as 18,000-byte XZ parts under `github_parts/`. Run `reassemble_case.sh` from the repository root to rebuild the ZIP and verify both XZ-stream and ZIP SHA-256 checksums.

# Gerber and drill archive parts

The current 7 December 2026 fabrication ZIP is split into 44 GitHub-safe binary parts.

From the repository root:

```sh
cat manufacturing/board-fab-2026-12-07.zip.part* > board-fab-2026-12-07.zip
sha256sum board-fab-2026-12-07.zip
unzip -t board-fab-2026-12-07.zip
```

Expected SHA-256: `2e71ba3a9e0a4b22599f0e436f2e132fe1e380bc539813a0db1e3534799be39d`

Contains front/back copper, soldermask, paste, silkscreen, Edge.Cuts, Gerber job, separate PTH/NPTH Excellon drill files and drill-map PDFs, plus BOM and placement CSVs. Prototype only; inspect the fabrication preview and review `hardware/kicad/REV_P_STATUS.md` before ordering.
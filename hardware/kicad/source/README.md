# KiCad source backup parts

The original editable KiCad PCB and schematic are stored as XZ-compressed multipart files to keep each GitHub object within the transfer limit.

From the repository root, run:

```sh
cat hardware/kicad/source/board.kicad_pcb.xz.part* > board.kicad_pcb.xz
xz -t board.kicad_pcb.xz
xz -dc board.kicad_pcb.xz > board.kicad_pcb
cat hardware/kicad/source/board.kicad_sch.xz.part* > board.kicad_sch.xz
xz -t board.kicad_sch.xz
xz -dc board.kicad_sch.xz > board.kicad_sch
cat hardware/kicad/source/DESIGN.md.xz.part* > DESIGN.md.xz
xz -t DESIGN.md.xz
xz -dc DESIGN.md.xz > DESIGN.md
```

Checksums of the compressed source archives:
- PCB: `dc105656506c1fc6baa5c0e0f53ef0217cb33bb6547e763aa4c15b8873be5228`
- Schematic: `fe122d121217e37252dad58e211e48f13f4fb7d5907fbaaf0e74893912d3132a`
- Design note: `e7ebfbd4d0c417a781033bf4ad2bb1254f56d48cd410f10958a1ed346859ea33`

The source files are from the Rev P engineering candidate dated 7 December 2026. They are not a manufacturing approval; consult `hardware/kicad/REV_P_STATUS.md` first.
#!/bin/sh
set -eu
cat hardware/kicad/source/board.kicad_pcb.xz.part* > board.kicad_pcb.xz
xz -t board.kicad_pcb.xz
xz -dc board.kicad_pcb.xz > board.kicad_pcb
cat hardware/kicad/source/board.kicad_sch.xz.part* > board.kicad_sch.xz
xz -t board.kicad_sch.xz
xz -dc board.kicad_sch.xz > board.kicad_sch
cat hardware/kicad/source/DESIGN.md.xz.part* > DESIGN.md.xz
xz -t DESIGN.md.xz
xz -dc DESIGN.md.xz > DESIGN.md
printf 'Reassembled KiCad PCB, schematic and DESIGN.md.\n'
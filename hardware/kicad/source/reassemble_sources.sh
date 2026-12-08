#!/bin/sh
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/../../.." && pwd)
SRC="$ROOT/hardware/kicad/source"
cat "$SRC"/board.kicad_pcb.xz.part* > "$SRC/board.kicad_pcb.xz"
xz -t "$SRC/board.kicad_pcb.xz"
xz -dc "$SRC/board.kicad_pcb.xz" > "$ROOT/board.kicad_pcb"
cat "$SRC"/board.kicad_sch.xz.part* > "$SRC/board.kicad_sch.xz"
xz -t "$SRC/board.kicad_sch.xz"
xz -dc "$SRC/board.kicad_sch.xz" > "$ROOT/board.kicad_sch"
cat "$SRC"/DESIGN.md.xz.part* > "$SRC/DESIGN.md.xz"
xz -t "$SRC/DESIGN.md.xz"
xz -dc "$SRC/DESIGN.md.xz" > "$ROOT/DESIGN.md"
(cd "$SRC" && sha256sum -c SHA256SUMS.txt)
echo 'Reassembled current KiCad PCB, schematic and design notes from multipart XZ archives.'

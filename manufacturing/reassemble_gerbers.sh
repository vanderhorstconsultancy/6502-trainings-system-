#!/bin/sh
set -eu
cat manufacturing/board-fab-2026-12-07.zip.part* > board-fab-2026-12-07.zip
sha256sum -c <<'SUM'
2e71ba3a9e0a4b22599f0e436f2e132fe1e380bc539813a0db1e3534799be39d  board-fab-2026-12-07.zip
SUM
unzip -t board-fab-2026-12-07.zip
#!/bin/sh
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/../.." && pwd)
XZ="$ROOT/release/03_enclosure/RevP_ASA_Case_2026-12-08.zip.xz"
ZIP="$ROOT/release/03_enclosure/RevP_ASA_Case_2026-12-08.zip"
xz -t "$XZ"
xz -dc "$XZ" > "$ZIP"
(cd "$ROOT/release/03_enclosure" && sha256sum -c SHA256_2026-12-08.txt)
echo "Reassembled $ZIP"

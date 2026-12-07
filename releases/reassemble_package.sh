#!/bin/sh
set -eu
cd "$(dirname "$0")"
cat 6502_RevP_Engineering_Package.tar.xz.part00 6502_RevP_Engineering_Package.tar.xz.part01 6502_RevP_Engineering_Package.tar.xz.part02 6502_RevP_Engineering_Package.tar.xz.part03 6502_RevP_Engineering_Package.tar.xz.part04 6502_RevP_Engineering_Package.tar.xz.part05 > 6502_RevP_Engineering_Package.tar.xz
echo "43b116c4a726380d5300f8099750de8750659b752bee6113da3f4d58312e0593  6502_RevP_Engineering_Package.tar.xz" | sha256sum -c -
tar -xJf 6502_RevP_Engineering_Package.tar.xz
echo "Rev P package extracted."

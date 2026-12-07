#!/bin/sh
set -eu
cd "$(dirname "$0")"
cat 6502_RevP_Engineering_Package.tar.xz.part00 6502_RevP_Engineering_Package.tar.xz.part01 6502_RevP_Engineering_Package.tar.xz.part02 6502_RevP_Engineering_Package.tar.xz.part03 6502_RevP_Engineering_Package.tar.xz.part04 6502_RevP_Engineering_Package.tar.xz.part05 6502_RevP_Engineering_Package.tar.xz.part06 > 6502_RevP_Engineering_Package.tar.xz
echo "9614f37d17b3eaadce6c6bbdf35b184ba3ea7824e3bfec65d1e173f5bc51bb26  6502_RevP_Engineering_Package.tar.xz" | sha256sum -c -
tar -xJf 6502_RevP_Engineering_Package.tar.xz
echo "Rev P package extracted."

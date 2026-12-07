# Reconstruct the complete Rev P release package

The complete engineering package is stored as seven raw binary pieces in this directory:

- 6502_RevP_Engineering_Package.tar.xz.part00
- 6502_RevP_Engineering_Package.tar.xz.part01
- 6502_RevP_Engineering_Package.tar.xz.part02
- 6502_RevP_Engineering_Package.tar.xz.part03
- 6502_RevP_Engineering_Package.tar.xz.part04
- 6502_RevP_Engineering_Package.tar.xz.part05
- 6502_RevP_Engineering_Package.tar.xz.part06

After cloning/downloading the repository, run reassemble_package.sh (Linux/macOS) or reassemble_package.bat (Windows). The script concatenates the parts, checks the SHA256, then extracts the TAR.XZ archive.

Expected archive SHA256:
9614f37d17b3eaadce6c6bbdf35b184ba3ea7824e3bfec65d1e173f5bc51bb26

The archive contains the current KiCad project and libraries, Gerber/drill ZIP, BOM workbook and CSVs, BIOS/monitor/MS BASIC source and ROM images, enclosure STL/3MF/STEP files, assembly checklist, verification reports and design notes.

The firmware default is 28,800 baud, 8N1. The ROM binary and Intel HEX are verified byte-for-byte.

The Gerber package is for a single first-article prototype after factory-preview inspection. It is not production-qualified.

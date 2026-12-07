# Reconstruct the complete Rev P release package

The complete engineering package is stored as six raw binary pieces in this directory:

- 6502_RevP_Engineering_Package.tar.xz.part00
- 6502_RevP_Engineering_Package.tar.xz.part01
- 6502_RevP_Engineering_Package.tar.xz.part02
- 6502_RevP_Engineering_Package.tar.xz.part03
- 6502_RevP_Engineering_Package.tar.xz.part04
- 6502_RevP_Engineering_Package.tar.xz.part05

After cloning/downloading the repository, run reassemble_package.sh (Linux/macOS) or reassemble_package.bat (Windows). The script concatenates the parts, checks the SHA256, then extracts the TAR.XZ archive.

Expected archive SHA256:
43b116c4a726380d5300f8099750de8750659b752bee6113da3f4d58312e0593

The archive contains the current KiCad project and libraries, Gerber/drill ZIP, BOM workbook and CSVs, BIOS/monitor/MS BASIC source and ROM images, enclosure STL/3MF/STEP files, assembly checklist, verification reports and design notes.

The Gerber package is for a single first-article prototype after factory-preview inspection. It is not production-qualified.

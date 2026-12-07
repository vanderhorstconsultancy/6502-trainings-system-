@echo off
pushd "%~dp0"
copy /b 6502_RevP_Engineering_Package.tar.xz.part00+6502_RevP_Engineering_Package.tar.xz.part01+6502_RevP_Engineering_Package.tar.xz.part02+6502_RevP_Engineering_Package.tar.xz.part03+6502_RevP_Engineering_Package.tar.xz.part04+6502_RevP_Engineering_Package.tar.xz.part05 6502_RevP_Engineering_Package.tar.xz
certutil -hashfile 6502_RevP_Engineering_Package.tar.xz SHA256
echo Expected SHA256: 43b116c4a726380d5300f8099750de8750659b752bee6113da3f4d58312e0593
echo Use 7-Zip to extract the TAR.XZ archive.
popd

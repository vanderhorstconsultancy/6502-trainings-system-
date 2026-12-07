@echo off
pushd "%~dp0"
copy /b 6502_RevP_Engineering_Package.tar.xz.part00+6502_RevP_Engineering_Package.tar.xz.part01+6502_RevP_Engineering_Package.tar.xz.part02+6502_RevP_Engineering_Package.tar.xz.part03+6502_RevP_Engineering_Package.tar.xz.part04+6502_RevP_Engineering_Package.tar.xz.part05+6502_RevP_Engineering_Package.tar.xz.part06 6502_RevP_Engineering_Package.tar.xz
certutil -hashfile 6502_RevP_Engineering_Package.tar.xz SHA256
echo Expected SHA256: 9614f37d17b3eaadce6c6bbdf35b184ba3ea7824e3bfec65d1e173f5bc51bb26
echo Use 7-Zip to extract the TAR.XZ archive.
popd

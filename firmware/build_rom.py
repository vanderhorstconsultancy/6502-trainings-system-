#!/usr/bin/env python3
"""Cross-platform build for the Rev P 32 KiB Microsoft BASIC ROM image."""
from pathlib import Path
import os
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
BUILD = ROOT / "build"
TOOLS = ROOT / "tools" / "cc65" / "bin"


def find_tool(name):
    env_value = os.environ.get(name.upper())
    if env_value:
        return env_value
    suffix = ".exe" if os.name == "nt" else ""
    bundled = TOOLS / (name + suffix)
    if bundled.is_file() and (os.name == "nt" or os.access(bundled, os.X_OK)):
        return str(bundled)
    found = shutil.which(name) or shutil.which(name + ".exe")
    if found:
        return found
    if os.name != "nt":
        build_tools = ROOT / "tools" / "build_cc65.sh"
        if build_tools.exists():
            subprocess.run([str(build_tools)], cwd=ROOT, check=True)
            if bundled.is_file():
                return str(bundled)
    raise SystemExit(
        f"{name} not found. Install cc65 ca65/ld65 and put them on PATH, "
        "or set CA65/LD65 to their executable paths. Windows users can use "
        "WSL or install the Windows cc65 binaries."
    )


def run(args):
    print("+", " ".join(map(str, args)), flush=True)
    subprocess.run(list(map(str, args)), cwd=ROOT, check=True)


def main():
    BUILD.mkdir(exist_ok=True)
    ca65 = find_tool("ca65")
    ld65 = find_tool("ld65")
    run([sys.executable, ROOT / "prepare_msbasic.py"])
    run([ca65, "--feature", "force_range", "-g", "-l", BUILD / "msbasic.lst",
         "-o", BUILD / "msbasic.o", ROOT / "src" / "msbasic_revp.s"])
    run([ca65, "-g", "-l", BUILD / "bios.lst", "-o", BUILD / "bios.o",
         ROOT / "src" / "bios.s"])
    run([ca65, "-g", "-l", BUILD / "basic_stubs.lst", "-o", BUILD / "basic_stubs.o",
         ROOT / "src" / "basic_stubs.s"])
    run([ca65, "-g", "-l", BUILD / "monitor.lst", "-o", BUILD / "monitor.o",
         ROOT / "src" / "monitor.s"])
    run([ca65, "-g", "-l", BUILD / "eeprom_updater.lst", "-o", BUILD / "eeprom_updater.o",
         ROOT / "src" / "eeprom_updater.s"])
    run([ld65, "-C", ROOT / "revp.cfg", "-m", BUILD / "revp.map",
         "-Ln", BUILD / "revp.lbl", "--dbgfile", BUILD / "revp.dbg",
         "-o", BUILD / "revp_rom_payload.bin", BUILD / "monitor.o",
         BUILD / "msbasic.o", BUILD / "bios.o", BUILD / "basic_stubs.o",
         BUILD / "eeprom_updater.o"])
    run([sys.executable, ROOT / "tools" / "package_rom.py"])
    run([sys.executable, ROOT / "tools" / "bin_to_ihex.py"])
    run([sys.executable, ROOT / "tools" / "verify_ihex.py"])


if __name__ == "__main__":
    main()
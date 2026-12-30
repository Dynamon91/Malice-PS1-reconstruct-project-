#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
SDK=${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}
CORE=${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}
test -f .toolchain/libretro.h
test -f "$CORE"
mkdir -p build/bios
gcc -O2 -I.toolchain tests/psx_harness.c -ldl -o build/psx_harness
OFF=$("$SDK/bin/mipsel-none-elf-nm" build/malice-calibration.elf | awk '$3=="g_trace"{print $1}')
for f in exe cue; do
 stdbuf -o0 build/psx_harness "$(realpath "$CORE")" "$PWD/build/malice-calibration.$f" "$OFF" > "build/test-$f.log" 2>&1
 grep -E 'PASS|move z|jump y' "build/test-$f.log"
done

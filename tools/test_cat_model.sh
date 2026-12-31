#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
SDK=${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}
CORE=${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}
ROOT=${1:-build}
gcc -O2 -I.toolchain tests/psx_harness.c -ldl -o build/psx_catmodel_harness
OFF=$("$SDK/bin/mipsel-none-elf-nm" "$ROOT/malice-calibration.elf" | awk '$3=="g_trace"{print $1}')
for f in exe cue; do
 mkdir -p "$ROOT/catmodel-$f"
 stdbuf -o0 build/psx_catmodel_harness "$(realpath "$CORE")" "$PWD/$ROOT/malice-calibration.$f" "$OFF" catmodel > "$ROOT/catmodel-$f/trace.log" 2>&1
 cp build/catmodel-[0-7].ppm "$ROOT/catmodel-$f/"
 grep '^CATMODEL' "$ROOT/catmodel-$f/trace.log"
done

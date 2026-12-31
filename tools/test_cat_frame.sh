#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
SDK=${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}
CORE=${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}
ROOT=${1:-build}
gcc -O2 -I.toolchain tests/psx_harness.c -ldl -o build/psx_catframe_harness
OFF=$("$SDK/bin/mipsel-none-elf-nm" "$ROOT/malice-calibration.elf" | awk '$3=="g_trace"{print $1}')
for f in exe cue; do
 mkdir -p "$ROOT/catframe-$f"
 stdbuf -o0 build/psx_catframe_harness "$(realpath "$CORE")" "$PWD/$ROOT/malice-calibration.$f" "$OFF" catframe > "$ROOT/catframe-$f/trace.log" 2>&1
 cp build/catframe-[01]-*.ppm "$ROOT/catframe-$f/"
 grep '^CATFRAME' "$ROOT/catframe-$f/trace.log"
done

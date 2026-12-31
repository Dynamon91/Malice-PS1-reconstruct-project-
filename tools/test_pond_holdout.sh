#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
SDK=${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}
CORE=${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}
R=${1:-build};P="$PWD";C=$(realpath "$CORE");B=$(realpath "$R")
gcc -O2 -I.toolchain tests/psx_harness.c -ldl -o build/psx_pondholdout
OFF=$("$SDK/bin/mipsel-none-elf-nm" "$B/malice-calibration.elf" | awk '$3=="g_trace"{print $1}')
for mode in pondcross pondwalkoff;do for f in exe cue;do
 T="$B/$mode-$f";mkdir -p "$T/build/bios"
 (cd "$T";stdbuf -o0 "$P/build/psx_pondholdout" "$C" "$B/malice-calibration.$f" "$OFF" "$mode" >trace.log 2>&1; cp build/$mode-*.ppm .)
 grep -E '^PONDCROSS|^PONDWALKOFF|^PASS C shoreline jump|^PASS C plain pad' "$T/trace.log"
done;done

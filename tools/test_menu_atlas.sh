#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
SDK=${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}
CORE=${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}
R=${1:-build}
P="$PWD";C="$(realpath "$CORE")"
gcc -O2 -I.toolchain tests/psx_harness.c -ldl -o build/psx_menuatlas_harness
OFF=$("$SDK/bin/mipsel-none-elf-nm" "$R/malice-calibration.elf" | awk '$3=="g_trace"{print $1}')
for f in exe cue;do
 T="$(realpath "$R")/menuatlas-$f";mkdir -p "$T/build/bios"
 (cd "$T";stdbuf -o0 "$P/build/psx_menuatlas_harness" "$C" "$P/$R/malice-calibration.$f" "$OFF" menuatlas >trace.log 2>&1; cp build/matlas-*.ppm .)
 grep '^MATLAS' "$T/trace.log"
done

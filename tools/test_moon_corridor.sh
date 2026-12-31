#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
SDK=${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}
CORE=${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}
R=${1:-build};P="$PWD";C=$(realpath "$CORE");B=$(realpath "$R")
gcc -O2 -I.toolchain tests/psx_harness.c -ldl -o build/psx_moon_corridor
OFF=$("$SDK/bin/mipsel-none-elf-nm" "$B/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
for f in exe cue;do
 T="$B/mooncorridor-$f";mkdir -p "$T/build/bios"
 (cd "$T";stdbuf -o0 "$P/build/psx_moon_corridor" "$C" "$B/malice-calibration.$f" "$OFF" mooncorridor >trace.log 2>&1; cp build/mooncorridor-*.ppm .)
 grep -E '^MOONCORRIDOR|^MOONBENCH|^MOONPACKETSUMMARY|^PASS MOONCORRIDOR' "$T/trace.log"
done

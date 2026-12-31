#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
SDK=${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}
CORE=${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}
R=${1:-build}
P="$PWD"; C=$(realpath "$CORE"); B=$(realpath "$R")
gcc -O2 -I.toolchain tests/psx_harness.c -ldl -o build/psx_pondmodel
OFF=$("$SDK/bin/mipsel-none-elf-nm" "$B/malice-calibration.elf" | awk '$3=="g_trace"{print $1}')
LEAF=$("$SDK/bin/mipsel-none-elf-nm" -S "$B/malice-calibration.elf" | awk '$4=="pond_leaf" && $2=="00002490"{print $1}')
SHORE=$("$SDK/bin/mipsel-none-elf-nm" -S "$B/malice-calibration.elf" | awk '$4=="pond_shore" && $2=="000003c0"{print $1}')
for f in exe cue;do
 T="$B/pondmodel-$f";mkdir -p "$T/build/bios"
 (cd "$T";stdbuf -o0 "$P/build/psx_pondmodel" "$C" "$B/malice-calibration.$f" "$OFF" pondmodel ${LEAF:+$LEAF} ${SHORE:+$SHORE} >trace.log 2>&1; cp build/pondmodel-*.ppm .)
 grep -E '^PONDMODEL|^PONDRIM|^PONDSHORE|^PASS native cached shore|^PASS native cached pond|^PASS C pond 600' "$T/trace.log"
done

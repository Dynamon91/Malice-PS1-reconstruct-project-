#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
SDK=${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}
CORE=${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}
R=${1:-build};P="$PWD";C=$(realpath "$CORE");B=$(realpath "$R")
gcc -O2 -I.toolchain tests/psx_harness.c -ldl -o build/psx_pondcap
OFF=$("$SDK/bin/mipsel-none-elf-nm" "$B/malice-calibration.elf" | awk '$3=="g_trace"{print $1}')
CAP=$("$SDK/bin/mipsel-none-elf-nm" -S "$B/malice-calibration.elf" | awk '$4=="pond_cap" && $2=="00000378"{print $1}')
for f in exe cue;do
 T="$B/pondcap-$f";mkdir -p "$T/build/bios"
 (cd "$T";stdbuf -o0 "$P/build/psx_pondcap" "$C" "$B/malice-calibration.$f" "$OFF" pondcap ${CAP:+$CAP} >trace.log 2>&1; cp build/pondcap-*.ppm .)
 grep -E '^PONDCAP|^CAPRIM|^CAPSTEM|^PASS native cached blue cap|^PASS C pond 600' "$T/trace.log"
done

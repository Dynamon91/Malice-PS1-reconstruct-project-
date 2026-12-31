#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
SDK=${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}
CORE=${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}
R="${1:-build}"
P="$PWD";mkdir -p "$R/witch-entry"/{left,right}-{exe,cue}
gcc -O2 -I.toolchain tests/psx_harness.c -ldl -o build/psx_witchdialogentry
OFF=$("$SDK/bin/mipsel-none-elf-nm" build/malice-calibration.elf | awk '$3=="g_trace"{print $1}')
C="$(realpath "$CORE")"
for d in left right;do for f in exe cue;do
 T="$(realpath "$R/witch-entry/$d-$f")";mkdir -p "$T/build/bios"
 (cd "$T";stdbuf -o0 "$P/build/psx_witchdialogentry" "$C" "$P/build/malice-calibration.$f" "$OFF" "witchdialog$d" >trace.log 2>&1; cp build/witchdialog-side.ppm view.ppm)
 grep '^WDIALOG' "$T/trace.log"
done;done

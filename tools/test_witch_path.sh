#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
SDK=${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}
CORE=${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}
ROOT=${1:-build}
MODE=${MODE:-witchpath}
gcc -O2 -I.toolchain tests/psx_harness.c -ldl -o build/psx_witchpath_harness
OFF=$("$SDK/bin/mipsel-none-elf-nm" "$ROOT/malice-calibration.elf" | awk '$3=="g_trace"{print $1}')
for f in exe cue; do
 mkdir -p "$ROOT/witchpath-$f"
 stdbuf -o0 build/psx_witchpath_harness "$(realpath "$CORE")" "$PWD/$ROOT/malice-calibration.$f" "$OFF" "$MODE" > "$ROOT/witchpath-$f/trace.log" 2>&1
 if [ "$MODE" = witchpathdiag ]; then cp build/witchpath-{approach,dialog}.ppm "$ROOT/witchpath-$f/"; else cp build/witchpath-*.ppm "$ROOT/witchpath-$f/"; fi
 grep -E '^WPATH|^WITCHCAM|^PASS C witch 600' "$ROOT/witchpath-$f/trace.log"
done

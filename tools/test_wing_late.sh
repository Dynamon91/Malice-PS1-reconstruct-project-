#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
P="$PWD";SDK=${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux};CORE=${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}
gcc -O0 -I.toolchain tests/wing_late_harness.c -ldl -o build/psx_wing_late
OFF=$("$SDK/bin/mipsel-none-elf-nm" build/malice-calibration.elf | awk '$3=="g_trace"{print $1}')
C="$(realpath "$CORE")"
for f in exe cue;do
 T="$P/build/winglate-$f";mkdir -p "$T/build/bios"
 (cd "$T";stdbuf -o0 "$P/build/psx_wing_late" "$C" "$P/build/malice-calibration.$f" "$OFF" winglate >trace.log 2>&1; cp build/winglate-*.ppm .)
 grep -E '^WINGLATEBENCH|^PASS WINGLATE' "$T/trace.log"
done

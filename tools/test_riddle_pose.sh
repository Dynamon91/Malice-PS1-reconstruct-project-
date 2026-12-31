#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
P="$PWD";SDK=${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux};CORE=${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}
gcc -O2 -I.toolchain tests/psx_harness.c -ldl -o build/psx_riddle_pose
OFF=$("$SDK/bin/mipsel-none-elf-nm" build/malice-calibration.elf | awk '$3=="g_trace"{print $1}')
C="$(realpath "$CORE")"
for f in exe cue;do
 T="$P/build/riddlepose-$f";mkdir -p "$T/build/bios"
 (cd "$T";stdbuf -o0 "$P/build/psx_riddle_pose" "$C" "$P/build/malice-calibration.$f" "$OFF" riddlepose >trace.log 2>&1; cp build/riddlepose-*.ppm .)
 grep -E '^RIDDLEEND|^PASS RIDDLEPOSE' "$T/trace.log"
done

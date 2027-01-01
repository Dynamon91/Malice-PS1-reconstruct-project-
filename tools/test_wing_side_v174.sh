#!/usr/bin/env bash
# Requires the standard wing-related and full-suite captures in built checkouts.
# Baseline and candidate captures are created separately, never overwritten.
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O/base" "$O/patch"
SDK="$(realpath "$P/.toolchain/sdk/PSn00bSDK-0.24-Linux")"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
gcc -O0 -I"$P/.toolchain" "$P/tests/wing_edge_harness.c" -ldl -o "$O/probe"
for source in base patch;do
 D="$B"; [[ "$source" != patch ]] || D="$P"
 off=$("$SDK/bin/mipsel-none-elf-nm" "$D/build/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
 [[ -n "$off" ]]
 for mode in left right jump;do
  for fmt in exe cue;do
   T="$O/$source/baseline-$mode"; [[ "$fmt" != cue ]] || T="$T-cue"
   [[ "$source" != patch ]] || T="$O/$source/edge-$mode-$fmt"
   mkdir -p "$T/build/bios"
   (cd "$T";stdbuf -o0 "$O/probe" "$CORE" "$D/build/malice-calibration.$fmt" "$off" "$mode" >trace.log 2>&1)
  done
 done
done
python "$P/tests/check_wing_side_v174.py" "$B" "$P" "$O/base" --candidate-probes "$O/patch"

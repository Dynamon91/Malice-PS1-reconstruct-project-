#!/usr/bin/env bash
# Requires the separately archived v0.281 source/build and a compatible
# PCSX-ReARMed libretro core; no original game assets or BIOS included.
set -euo pipefail
candidate=$(realpath "${1:?candidate root}"); baseline=$(realpath "${2:?baseline v0.281 root}"); core=$(realpath "${3:?PCSX-ReARMed core}"); include=$(realpath "${4:?libretro include directory}")
harness=$(mktemp); endurance=$(mktemp)
trap 'rm -f "$harness" "$endurance"' EXIT
gcc -O0 -I "$include" "$candidate/tests/psx_skull_camera_v282.c" -ldl -lm -o "$harness"
gcc -O2 -I "$include" "$candidate/tests/psx_endurance_v233.c" -ldl -o "$endurance"
for f in exe cue; do
 for mode in skullorbit skullside; do
  for root in "$baseline" "$candidate"; do
   off=$(awk '/ g_trace$/{print $1;exit}' "$root/build/calibration.map")
   out="$root/build/v282-repro-$mode-$f"; mkdir -p "$out/build/bios"
   (cd "$out"; timeout 900 stdbuf -o0 "$harness" "$core" "$root/build/malice-calibration.$f" "$off" "$mode" >trace.log 2>&1)
  done
  python3 "$candidate/tests/check_skull_camera_v282.py" "$baseline/build/v282-repro-$mode-$f/trace.log" "$candidate/build/v282-repro-$mode-$f/trace.log" "$candidate/src/day_skull_mesh.h"
 done
 off=$(awk '/ g_trace$/{print $1;exit}' "$candidate/build/calibration.map")
 out="$candidate/build/v282-repro-full-$f"; mkdir -p "$out/build/bios"
 (cd "$out"; timeout 900 stdbuf -o0 "$harness" "$core" "$candidate/build/malice-calibration.$f" "$off" >trace.log 2>&1)
 test "$(grep -c '^PASS' "$out/trace.log")" -eq 242
 out="$candidate/build/v282-repro-endurance-$f"; mkdir -p "$out/build/bios"
 (cd "$out"; timeout 900 stdbuf -o0 "$endurance" "$core" "$candidate/build/malice-calibration.$f" "$off" 0x75bcd15 >trace.log 2>&1)
 grep '^PASS STRESS' "$out/trace.log"
done

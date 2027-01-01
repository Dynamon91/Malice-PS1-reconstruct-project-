#!/usr/bin/env bash
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for kind in old new marker diag;do
 D="$O/$kind";mkdir "$D";S="$P";[[ "$kind" == old ]]&&S="$B"
 cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D"
 ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain"
 if [[ "$kind" == marker ]];then (cd "$D";patch -p1 < "$P/tests/dayhair_marker_v221.patch");fi
 if [[ "$kind" == diag ]];then (cd "$D";patch -p1 < "$P/tests/dayhair_vram_v221.patch");fi
 (cd "$D";make -j1 disc)
 off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 if [[ "$kind" != diag ]];then
  gcc -O0 -I"$D/.toolchain" "$D/tests/psx_harness.c" -ldl -o "$D/full-test"
  gcc -O0 -I"$D/.toolchain" "$P/tests/day_hair_light_harness.c" -ldl -o "$D/short-test"
  gcc -O0 -I"$D/.toolchain" "$P/tests/day_hair_boundary_harness.c" -ldl -o "$D/boundary-test"
 else
  gcc -O0 -I"$D/.toolchain" "$P/tests/day_hair_vram_harness.c" -ldl -o "$D/vram-test"
  addr=$( "$D/.toolchain/sdk/PSn00bSDK-0.24-Linux/bin/mipsel-none-elf-nm" "$D/build/malice-calibration.elf"|awk '/ hairvram$/{print $1;exit}');test -n "$addr"
 fi
 for f in exe cue;do
  [[ "$kind" == marker && "$f" == cue ]]&&continue
  if [[ "$kind" != diag ]];then
   for mode in full short boundary;do
    T="$D/build/dayhair-$mode-$f";mkdir -p "$T/build/bios";(cd "$T";stdbuf -o0 "$D/$mode-test" "$CORE" "$D/build/malice-calibration.$f" "$off" >trace.log 2>&1)
   done
  else
   T="$D/build/dayhair-vram-$f";mkdir -p "$T/build/bios";(cd "$T";stdbuf -o0 "$D/vram-test" "$CORE" "$D/build/malice-calibration.$f" "$off" "$addr" >trace.log 2>&1)
  fi
 done
done
python "$P/tests/check_day_hair_v221.py" "$O/old" "$O/new" "$O/marker" "$O/diag"
if [[ $# -ge 4 ]];then python "$P/tests/check_day_hair_source_v221.py" "$O/old" "$O/new" "$O/marker" "$4";fi

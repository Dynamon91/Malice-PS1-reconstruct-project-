#!/usr/bin/env bash
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for kind in old new old-marker new-marker;do
 D="$O/$kind";mkdir "$D";S="$P";[[ "$kind" == old || "$kind" == old-marker ]]&&S="$B"
 cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D"
 ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain"
 if [[ "$kind" == *-marker ]];then (cd "$D";patch -p1 < "$P/tests/creature_body_marker_${kind%-marker}_v220.patch");fi
 (cd "$D";make -j1 disc)
 off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 gcc -O0 -I"$D/.toolchain" "$D/tests/psx_harness.c" -ldl -o "$D/full-test"
 gcc -O0 -I"$D/.toolchain" "$D/tests/day_creature_harness.c" -ldl -o "$D/direct-test"
 gcc -O0 -I"$D/.toolchain" "$D/tests/day_creature_orbit_harness.c" -ldl -o "$D/orbit-test"
 (cd "$D";patch -p1 < "$P/tests/creature_body_close_v220.patch")
 gcc -O0 -I"$D/.toolchain" "$D/tests/day_creature_orbit_harness.c" -ldl -o "$D/close-test"
 for f in exe cue;do
  [[ "$kind" == *-marker && "$f" == cue ]]&&continue
  for mode in full direct orbit close;do
   T="$D/build/creature-body-$mode-$f";mkdir -p "$T/build/bios";args=();[[ "$mode" == close ]]&&args=(close)
   (cd "$T";stdbuf -o0 "$D/$mode-test" "$CORE" "$D/build/malice-calibration.$f" "$off" "${args[@]}" >trace.log 2>&1)
  done
 done
done
python "$P/tests/check_day_creature_body_v220.py" "$O/old" "$O/new" "$O/old-marker" "$O/new-marker"

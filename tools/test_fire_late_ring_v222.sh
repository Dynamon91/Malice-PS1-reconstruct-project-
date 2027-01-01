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
 if [[ "$kind" == *-marker ]];then (cd "$D";patch -p1 < "$P/tests/fire_late_ring_marker_${kind%-marker}_v222.patch");fi
 (cd "$D";make -j1 disc)
 off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 gcc -O0 -I"$D/.toolchain" "$D/tests/psx_harness.c" -ldl -o "$D/full-test"
 (cd "$D";patch -p1 < "$P/tests/fire_late_ring_orbit_v222.patch")
 gcc -O0 -I"$D/.toolchain" "$D/tests/psx_harness.c" -ldl -o "$D/orbit-test"
 for f in exe cue;do
  [[ "$kind" == *-marker && "$f" == cue ]]&&continue
  T="$D/build/full-v222-$f";mkdir -p "$T/build/bios";(cd "$T";stdbuf -o0 "$D/full-test" "$CORE" "$D/build/malice-calibration.$f" "$off" >trace.log 2>&1)
  T="$D/build/firering-v222-$f";mkdir -p "$T/build/bios";(cd "$T";stdbuf -o0 "$D/orbit-test" "$CORE" "$D/build/malice-calibration.$f" "$off" firecorridor >trace.log 2>&1)
 done
done
python "$P/tests/check_fire_late_ring_v222.py" "$O/old" "$O/new" "$O/old-marker" "$O/new-marker"
if [[ $# -ge 4 ]];then python "$P/tests/check_fire_late_ring_source_v222.py" "$O/old" "$O/new" "$O/old-marker" "$O/new-marker" "$4";fi

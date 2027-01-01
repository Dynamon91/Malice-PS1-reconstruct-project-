#!/usr/bin/env bash
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for kind in old new marker-before marker-after;do
 D="$O/$kind";mkdir "$D";S="$P";[[ "$kind" == old || "$kind" == marker-before ]]&&S="$B"
 cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D"
 ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain"
 if [[ "$kind" == marker-before ]];then (cd "$D";patch -p1 < "$P/tests/stems_marker_before_v216.patch");fi
 if [[ "$kind" == marker-after ]];then (cd "$D";patch -p1 < "$P/tests/stems_marker_after_v216.patch");fi
 (cd "$D";make -j1 disc)
 off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 gcc -O0 -I"$D/.toolchain" "$D/tests/psx_harness.c" -ldl -o "$D/full-test"
 (cd "$D";patch -p1 < "$P/tests/stems_orbit_v216.patch")
 gcc -O0 -I"$D/.toolchain" "$D/tests/psx_harness.c" -ldl -o "$D/orbit-test"
 for f in exe cue;do
  [[ "$kind" == marker* && "$f" == cue ]]&&continue
  T="$D/build/full-$f";mkdir -p "$T/build/bios";(cd "$T";stdbuf -o0 "$D/full-test" "$CORE" "$D/build/malice-calibration.$f" "$off" >trace.log 2>&1)
  T="$D/build/cliffpalette-$f";mkdir -p "$T/build/bios";(cd "$T";stdbuf -o0 "$D/orbit-test" "$CORE" "$D/build/malice-calibration.$f" "$off" cliffpalette >trace.log 2>&1)
 done
done
python "$P/tests/check_cliff_stems_v216.py" "$O/old" "$O/new" "$O/marker-before" "$O/marker-after"

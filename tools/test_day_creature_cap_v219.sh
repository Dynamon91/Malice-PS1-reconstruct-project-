#!/usr/bin/env bash
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for kind in old new old-marker new-marker diag;do
 D="$O/$kind";mkdir "$D";S="$P";[[ "$kind" == old || "$kind" == old-marker ]]&&S="$B"
 cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D"
 ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain"
 if [[ "$kind" == *-marker ]];then (cd "$D";patch -p1 < "$P/tests/creature_cap_marker_${kind%-marker}_v219.patch");fi
 if [[ "$kind" == diag ]];then (cd "$D";patch -p1 < "$P/tests/creature_cap_vram_v219.patch");fi
 (cd "$D";make -j1 disc)
 off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 if [[ "$kind" != diag ]];then
  gcc -O0 -I"$D/.toolchain" "$D/tests/psx_harness.c" -ldl -o "$D/full-test"
  gcc -O0 -I"$D/.toolchain" "$D/tests/day_creature_harness.c" -ldl -o "$D/direct-test"
  gcc -O0 -I"$D/.toolchain" "$D/tests/day_creature_orbit_harness.c" -ldl -o "$D/orbit-test"
 fi
 if [[ "$kind" != *-marker ]];then
  (cd "$D";patch -p1 < "$P/tests/creature_cap_load_v219.patch")
  gcc -O0 -I"$D/.toolchain" "$D/tests/psx_harness.c" -ldl -o "$D/load-test"
 fi
 for f in exe cue;do
  [[ "$kind" == *-marker && "$f" == cue ]]&&continue
  if [[ "$kind" != diag ]];then
   for mode in full direct orbit;do
    T="$D/build/creature-cap-$mode-$f";mkdir -p "$T/build/bios";(cd "$T";stdbuf -o0 "$D/$mode-test" "$CORE" "$D/build/malice-calibration.$f" "$off" >trace.log 2>&1)
   done
  fi
  if [[ "$kind" != *-marker ]];then
   addr=();if [[ "$kind" == diag ]];then addr=("$( "$D/.toolchain/sdk/PSn00bSDK-0.24-Linux/bin/mipsel-none-elf-nm" "$D/build/malice-calibration.elf"|awk '/ cliffvram$/{print $1;exit}')");test -n "${addr[0]}";fi
   T="$D/build/creature-cap-load-$f";mkdir -p "$T/build/bios";(cd "$T";stdbuf -o0 "$D/load-test" "$CORE" "$D/build/malice-calibration.$f" "$off" cliffload "${addr[@]}" >trace.log 2>&1)
  fi
 done
done
python "$P/tests/check_day_creature_cap_v219.py" "$O/old" "$O/new" "$O/old-marker" "$O/new-marker"
for f in exe cue;do
 diff -u <(grep '^CLIFFLOAD' "$O/old/build/creature-cap-load-$f/trace.log") <(grep '^CLIFFLOAD' "$O/new/build/creature-cap-load-$f/trace.log")
 grep 'CLIFFVRAM.*hash 74e045d6 bad 0 adjacent 0' "$O/diag/build/creature-cap-load-$f/trace.log"
done

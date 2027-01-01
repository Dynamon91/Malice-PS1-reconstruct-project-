#!/usr/bin/env bash
# Actual native creature shape proof, both formats.
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O/old-omit" "$O/new-omit"
N="$O/old-omit";M="$O/new-omit"
for pair in "$B:$N" "$P:$M";do
 A="${pair%:*}";D="${pair#*:}";cp -a "$A"/{src,tests,tools,Makefile,disc.xml} "$D/"
 ln -s "$(realpath "$A/.toolchain")" "$D/.toolchain"
 sed -i 's/day_creature();day_foe_draw();/day_foe_draw();/' "$D/src/day_scene.h"
done
SDK="$(realpath "$P/.toolchain/sdk/PSn00bSDK-0.24-Linux")"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
cmp "$B/tests/psx_harness.c" "$P/tests/psx_harness.c"
gcc -O0 -I"$P/.toolchain" "$P/tests/day_creature_harness.c" -ldl -o "$O/creature-harness"
gcc -O0 -I"$P/.toolchain" "$P/tests/day_creature_orbit_harness.c" -ldl -o "$O/orbit-harness"
gcc -O2 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/full-harness"
for d in "$B" "$P" "$N" "$M";do
 (cd "$d"; make -j2 disc)
 off=$("$SDK/bin/mipsel-none-elf-nm" "$d/build/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
 for f in exe cue;do
  modes=(creature creature-orbit);if [[ "$d" == "$B" || "$d" == "$P" ]];then modes+=(full);fi
  for mode in "${modes[@]}";do
   T="$d/build/$mode-$f";[[ ! -e "$T" ]] || { echo "Probe exists: $T";exit 1; };mkdir -p "$T/build/bios"
   if [[ "$mode" == full ]];then
    (cd "$T";stdbuf -o0 "$O/full-harness" "$CORE" "$d/build/malice-calibration.$f" "$off" >trace.log 2>&1)
    cp "$T/trace.log" "$d/build/test-$f.log";if [[ "$f" == cue ]];then cp "$T/build/"*.ppm "$d/build/";fi
   else
    H="$O/creature-harness";[[ "$mode" != creature-orbit ]]||H="$O/orbit-harness"
    (cd "$T";stdbuf -o0 "$H" "$CORE" "$d/build/malice-calibration.$f" "$off" >trace.log 2>&1; cp build/creature-*.ppm .)
   fi
  done
 done
done
python "$P/tests/check_day_creature_v183.py" "$B" "$P" "$N" "$M"

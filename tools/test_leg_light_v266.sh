#!/usr/bin/env bash
# usage: v265 baseline, v266 candidate, v233 QA checkout, new output path
set -euo pipefail
B="$(realpath "$1")";P="$(realpath "$2")";QA="$(realpath "$3")";O="$(realpath -m "$4")";[[ ! -e "$O" ]];mkdir "$O"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for k in base new marker-old marker-new;do D="$O/$k";mkdir "$D";S="$P"; [[ "$k" == base || "$k" == marker-old ]]&&S="$B";cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D";ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain";done
for k in old new;do python "$P/tests/make_bird_leg_light_marker_v266.py" "$O/marker-$k";done
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_nest_support_route_v265.c" -ldl -lm -o "$O/full-test"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_nest_support_stress_v265.c" -ldl -lm -o "$O/stress-test"
gcc -O2 -I"$QA/.toolchain" "$QA/tests/psx_endurance_v233.c" -ldl -o "$O/endurance-test"
for k in base new marker-old marker-new;do D="$O/$k";(cd "$D";make -j1 disc);off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 for f in exe cue;do
  [[ "$k" == marker-* && "$f" == cue ]]&&continue
  S="$D/build/malice-calibration.$f"
  run(){ local T="$D/build/$1";shift;mkdir -p "$T/build/bios";(cd "$T";timeout 900 stdbuf -o0 "$1" "$CORE" "$S" "$off" "${@:2}" >trace.log 2>&1);}
  case "$k" in
   base)run "full-v265-$f" "$O/full-test";run "birdhead-v265-$f" "$O/full-test" birdheadmaterial;run "endurance-v265-$f" "$O/endurance-test" 0x75bcd15;run "contactstress-v265-$f" "$O/stress-test" headcontactstress;;
   new)run "full-v266-$f" "$O/full-test";run "birdhead-v266-$f" "$O/full-test" birdheadmaterial;run "endurance-v266-$f" "$O/endurance-test" 0x75bcd15;run "contactstress-v266-$f" "$O/stress-test" headcontactstress;;
   marker-*)run "full-v266-$f" "$O/full-test";run "birdhead-v266-$f" "$O/full-test" birdheadmaterial;;
  esac
 done
done
python "$P/tests/check_leg_light_v266.py" "$O/base" "$O/new" "$O/marker-old" "$O/marker-new"

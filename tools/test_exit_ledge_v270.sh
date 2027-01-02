#!/usr/bin/env bash
# usage: v269 baseline, v270 candidate, v233 QA checkout, new output path
set -euo pipefail
B="$(realpath "$1")";P="$(realpath "$2")";QA="$(realpath "$3")";O="$(realpath -m "$4")";[[ ! -e "$O" ]];mkdir "$O"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for k in base new marker-old marker-new;do D="$O/$k";mkdir "$D";S="$P"; [[ "$k" == base || "$k" == marker-old ]]&&S="$B";cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D";ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain";done
for k in old new;do python "$P/tests/make_exit_ledge_marker_v270.py" "$O/marker-$k";done
mkdir "$O/audit"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_exit_camera_v270.c" -ldl -lm -o "$O/camera"
gcc -O2 -I"$QA/.toolchain" "$QA/tests/psx_endurance_v233.c" -ldl -o "$O/endurance-test"
for k in base new marker-old marker-new;do D="$O/$k";(cd "$D";make -j1 disc);off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 for f in exe cue;do
  [[ "$k" == marker-* && "$f" == cue ]]&&continue
  S="$D/build/malice-calibration.$f"
  run(){ local T="$1";shift;mkdir -p "$T/build/bios";(cd "$T";timeout 900 stdbuf -o0 "$1" "$CORE" "$S" "$off" "${@:2}" >trace.log 2>&1);}
  case "$k" in
   base)run "$D/build/full-v269-$f" "$O/camera";run "$O/audit/baseline-v270-$f" "$O/camera" birdheadmaterial;run "$D/build/endurance-v269-$f" "$O/endurance-test" 0x75bcd15;;
   new)run "$D/build/full-v270-$f" "$O/camera";run "$D/build/candidate-v270-$f" "$O/camera" birdheadmaterial;run "$D/build/endurance-v270-$f" "$O/endurance-test" 0x75bcd15;;
   marker-*)run "$D/build/full-v270-$f" "$O/camera";run "$D/build/camera-v270-$f" "$O/camera" birdheadmaterial;;
  esac
 done
done
python "$P/tests/check_exit_ledge_v270.py" "$O/base" "$O/new" "$O/audit" "$O/marker-old" "$O/marker-new"

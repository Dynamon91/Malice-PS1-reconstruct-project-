#!/usr/bin/env bash
# usage: v257 baseline checkout, v258 candidate checkout, v233 QA checkout, new output dir
set -euo pipefail
B="$(realpath "$1")";P="$(realpath "$2")";QA="$(realpath "$3")";O="$(realpath -m "$4")";[[ ! -e "$O" ]];mkdir "$O"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for k in base new marker-old marker-new body-old body-new;do D="$O/$k";mkdir "$D";S="$P"; [[ "$k" == base || "$k" == marker-old ]]&&S="$B";cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D";ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain";done
for k in old new;do python "$P/tests/make_cliff_marker_probe_v258.py" "$O/marker-$k"; (cd "$O/body-$k";patch -p1 <"$P/tests/marker_body_$k-v258.patch");done
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_marker_probe_v258.c" -ldl -lm -o "$O/full-test"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_cliff_rim_orbit_v256.c" -ldl -lm -o "$O/orbit-test"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_riddle_sample_v253.c" -ldl -lm -o "$O/riddle-test"
gcc -O2 -I"$QA/.toolchain" "$QA/tests/psx_endurance_v233.c" -ldl -o "$O/endurance-test"
for k in base new marker-old marker-new body-old body-new;do D="$O/$k";(cd "$D";make -j1 disc);off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 for f in exe cue;do
  [[ "$k" == marker-* && "$f" == cue ]]&&continue
  S="$D/build/malice-calibration.$f"
  run(){ local T="$D/build/$1";shift;mkdir -p "$T/build/bios";(cd "$T";timeout 900 stdbuf -o0 "$1" "$CORE" "$S" "$off" "${@:2}" >trace.log 2>&1);}
  case "$k" in
   base)run "full-v257-$f" "$O/full-test";run "endurance-v257-$f" "$O/endurance-test" 0x75bcd15;run "cliffpalette-v257-$f" "$O/orbit-test" cliffpalette
    if [[ "$f" == exe ]];then run riddlesample-v258-baseline "$O/riddle-test" riddlepose;fi;;
   new)run "full-v258-$f" "$O/full-test";run "cliffpalette-v258-$f" "$O/orbit-test" cliffpalette;run "endurance-v258-$f" "$O/endurance-test" 0x75bcd15;run "riddlesample-v258-$f" "$O/riddle-test" riddlepose;run "markerprobe2-$f" "$O/full-test" markerprobe;;
   marker-*)run "full-v258-$f" "$O/full-test";run "cliffpalette-v258-$f" "$O/orbit-test" cliffpalette;;
   body-*)V=$("$D/.toolchain/sdk/PSn00bSDK-0.24-Linux/bin/mipsel-none-elf-nm" "$D/build/malice-calibration.elf"|awk '$3=="markerbody"{print $1}');run "markerprobe2-$f" "$O/full-test" markerprobe "$V";;
  esac
 done
done
python "$P/tests/check_cliff_marker_v258.py" "$O/base" "$O/new" "$O/marker-old" "$O/marker-new" "$O/body-old" "$O/body-new"

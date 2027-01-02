#!/usr/bin/env bash
# usage: v255 baseline, v256 candidate, v233 QA checkout, new output dir
set -euo pipefail
B="$(realpath "$1")";P="$(realpath "$2")";QA="$(realpath "$3")";O="$(realpath -m "$4")";[[ ! -e "$O" ]];mkdir "$O"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for k in base new marker-old marker-new vram;do D="$O/$k";mkdir "$D";S="$P"; [[ "$k" == base || "$k" == marker-old ]]&&S="$B";cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D";ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain";done
(cd "$O/marker-old";patch -p1 <"$P/tests/cliff_rim_marker_old-v256.patch");(cd "$O/marker-new";patch -p1 <"$P/tests/cliff_rim_marker_new-v256.patch");python "$P/tests/make_cliff_rim_marker_v256.py" "$O/marker-new"
(cd "$O/vram";patch -p1 <"$P/tests/cliff_rim_vram-v256.patch")
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/full-test"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_cliff_rim_orbit_v256.c" -ldl -o "$O/orbit-test"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_riddle_sample_v253.c" -ldl -o "$O/riddle-sample-test"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_cliff_rim_vram_v256.c" -ldl -o "$O/vram-test"
gcc -O2 -I"$QA/.toolchain" "$QA/tests/psx_endurance_v233.c" -ldl -o "$O/endurance-test"
for k in base new marker-old marker-new vram;do D="$O/$k";(cd "$D";make -j1 disc);off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 for f in exe cue;do
  [[ "$k" == marker-* && "$f" == cue ]]&&continue
  S="$D/build/malice-calibration.$f"
  run(){ local T="$D/build/$1";shift;mkdir -p "$T/build/bios";(cd "$T";timeout 900 stdbuf -o0 "$1" "$CORE" "$S" "$off" "${@:2}" >trace.log 2>&1);}
  case "$k" in
   base)run "full-v255-$f" "$O/full-test";run "endurance-v255-$f" "$O/endurance-test" 0x75bcd15;run "cliffpalette-v256-$f" "$O/orbit-test" cliffpalette;;
   new|marker-*)run "full-v256-$f" "$O/full-test";run "cliffpalette-v256-$f" "$O/orbit-test" cliffpalette
    if [[ "$k" == new ]];then run "endurance-v256-$f" "$O/endurance-test" 0x75bcd15;fi;;
   vram)V=$("$D/.toolchain/sdk/PSn00bSDK-0.24-Linux/bin/mipsel-none-elf-nm" "$D/build/malice-calibration.elf"|awk '$3=="cliffleafvram"{print $1}');run "vr-v256-$f" "$O/vram-test" cliffrimvram "$V";;
  esac
  if [[ "$f" == exe && ( "$k" == base || "$k" == new ) ]];then run "riddle-v256-exe" "$O/full-test" riddlepose;run "riddlesample-v256-exe" "$O/riddle-sample-test" riddlesample;fi
 done
done
python "$P/tests/check_cliff_rim_v256.py" "$O/base" "$O/new" "$O/marker-old" "$O/marker-new" "$O/vram"

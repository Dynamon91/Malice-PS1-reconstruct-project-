#!/usr/bin/env bash
# usage: v252 baseline, v253 candidate, v233 QA checkout, new output dir
set -euo pipefail
B="$(realpath "$1")";P="$(realpath "$2")";QA="$(realpath "$3")";O="$(realpath -m "$4")";[[ ! -e "$O" ]];mkdir "$O"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for k in base new marker vram diag-old diag-new;do D="$O/$k";mkdir "$D";S="$P";[[ "$k" == base ]]&&S="$B";cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D";ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain";done
(cd "$O/marker";patch -p1 <"$P/tests/escort_stone_marker-v253.patch");python "$P/tests/make_escort_stone_marker_v253.py" "$O/marker"
(cd "$O/vram";patch -p1 <"$P/tests/escort_stone_vram-v253.patch")
(cd "$O/diag-old";patch -p1 <"$P/tests/escort_stone_unprotected-v253.patch";patch -p1 <"$P/tests/escort_stone_body-v253.patch")
(cd "$O/diag-new";patch -p1 <"$P/tests/escort_stone_body-v253.patch")
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/full-test"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_escort_stone_probe_v253.c" -ldl -o "$O/stone-test"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_riddle_sample_v253.c" -ldl -o "$O/riddle-sample-test"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_escort_wall_vram_v242.c" -ldl -o "$O/vram-test"
gcc -O2 -I"$QA/.toolchain" "$QA/tests/psx_endurance_v233.c" -ldl -o "$O/endurance-test"
for k in base new marker vram diag-old diag-new;do D="$O/$k";(cd "$D";make -j1 disc);off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 for f in exe cue;do
  [[ "$k" == marker && "$f" == cue ]]&&continue
  S="$D/build/malice-calibration.$f"
  run(){ local T="$D/build/$1";shift;mkdir -p "$T/build/bios";(cd "$T";timeout 900 stdbuf -o0 "$1" "$CORE" "$S" "$off" "${@:2}" >trace.log 2>&1);}
  case "$k" in
   base)run "full-v252-$f" "$O/full-test";run "root-v252-$f" "$O/full-test" escortactor;run "endurance-v252-$f" "$O/endurance-test" 0x75bcd15;;
   new|marker)run "full-v253-$f" "$O/full-test";run "root-v253-$f" "$O/full-test" escortactor
    if [[ "$k" == new ]];then run "endurance-v253-$f" "$O/endurance-test" 0x75bcd15;run "stone3-v253-$f" "$O/stone-test" escortstoneprobe;fi;;
   vram)V=$("$D/.toolchain/sdk/PSn00bSDK-0.24-Linux/bin/mipsel-none-elf-nm" "$D/build/malice-calibration.elf"|awk '$3=="escortrootvram"{print $1}');run "vr-v253-$f" "$O/vram-test" escortnpcwall "$V";;
   diag-*)V=$("$D/.toolchain/sdk/PSn00bSDK-0.24-Linux/bin/mipsel-none-elf-nm" "$D/build/malice-calibration.elf"|awk '$3=="actorwall"{print $1}');run "stone3-v253-$f" "$O/stone-test" escortstoneprobe "$V";;
  esac
  if [[ "$f" == exe && ( "$k" == base || "$k" == new ) ]];then run "riddle-v253-exe" "$O/full-test" riddlepose;run "riddlesample-v253-exe" "$O/riddle-sample-test" riddlesample;fi
 done
done
python "$P/tests/check_escort_stone_v253.py" "$O/base" "$O/new" "$O/marker" "$O/vram" "$O/diag-old" "$O/diag-new"

#!/usr/bin/env bash
# usage: v253 baseline, v254 candidate, v233 QA checkout, new output dir
set -euo pipefail
B="$(realpath "$1")";P="$(realpath "$2")";QA="$(realpath "$3")";O="$(realpath -m "$4")";[[ ! -e "$O" ]];mkdir "$O"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
python "$P/tests/check_day_atlas_lossless_v254.py" "$B" "$P"
for k in base new vram phase-base phase-new;do D="$O/$k";mkdir "$D";S="$P"; [[ "$k" == *base ]]&&S="$B";cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D";ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain";done
(cd "$O/vram";patch -p1 <"$P/tests/day_atlas_readback_v254.patch")
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/full-test"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_escort_stone_probe_v253.c" -ldl -o "$O/stone-test"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_riddle_sample_v253.c" -ldl -o "$O/riddle-sample-test"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_day_hash_v254.c" -ldl -o "$O/dayhash-test"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_day_atlas_vram_reentry_v254.c" -ldl -o "$O/vram-test"
gcc -O2 -I"$QA/.toolchain" "$QA/tests/psx_endurance_v233.c" -ldl -o "$O/endurance-test"
for k in base new vram phase-base phase-new;do D="$O/$k"
 if [[ "$k" == phase-base ]];then python "$P/tests/make_day_phase_probe_v254.py" "$O/base/build/riddle-v253-exe/trace.log" "$O/phase-base" "$O/phase-new";fi
 (cd "$D";make -j1 disc);off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 for f in exe cue;do S="$D/build/malice-calibration.$f"
  run(){ local T="$D/build/$1";shift;mkdir -p "$T/build/bios";(cd "$T";timeout 900 stdbuf -o0 "$1" "$CORE" "$S" "$off" "${@:2}" >trace.log 2>&1);}
  case "$k" in
   base)run "full-v253-$f" "$O/full-test";run "endurance-v253-$f" "$O/endurance-test" 0x75bcd15;run "stone3-v253-$f" "$O/stone-test" escortstoneprobe;run "dayhash-v254-$f" "$O/dayhash-test" dayhash;;
   new)run "full-v254-$f" "$O/full-test";run "endurance-v254-$f" "$O/endurance-test" 0x75bcd15;run "stone-v254-$f" "$O/stone-test" escortstoneprobe;run "dayhash-v254-$f" "$O/dayhash-test" dayhash;;
   vram)V=$("$D/.toolchain/sdk/PSn00bSDK-0.24-Linux/bin/mipsel-none-elf-nm" "$D/build/malice-calibration.elf"|awk '$3=="dayatlasvram"{print $1}');run "vr-v254-$f" "$O/vram-test" dayatlasvram "$V";;
   phase-*)run "riddle-phase-$f" "$O/full-test" riddlepose;;
  esac
  if [[ "$f" == exe && ( "$k" == base || "$k" == new ) ]];then V=253;[[ "$k" == new ]]&&V=254;run "riddle-v$V-exe" "$O/full-test" riddlepose;run "riddlesample-v$V-exe" "$O/riddle-sample-test" riddlesample;fi
 done
done
python "$P/tests/check_day_atlas_native_v254.py" "$O/base" "$O/new" "$O/vram" "$O/phase-base" "$O/phase-new"

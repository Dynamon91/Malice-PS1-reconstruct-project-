#!/usr/bin/env bash
# usage: v256 baseline, v257 candidate, v233 QA checkout, new output dir
set -euo pipefail
B="$(realpath "$1")";P="$(realpath "$2")";QA="$(realpath "$3")";O="$(realpath -m "$4")";[[ ! -e "$O" ]];mkdir "$O"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for k in base new marker omit vram;do D="$O/$k";mkdir "$D";S="$P"; [[ "$k" == base || "$k" == omit ]]&&S="$B";cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D";ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain";done
(cd "$O/marker";patch -p1 <"$P/tests/terrace_patch_marker-v257.patch");python "$P/tests/make_terrace_patch_marker_v257.py" "$O/marker"
(cd "$O/omit";patch -p1 <"$P/tests/terrace_actor_omit-v257.patch");(cd "$O/vram";patch -p1 <"$P/tests/terrace_patch_vram-v257.patch")
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/full-test"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_cliff_rim_orbit_v256.c" -ldl -o "$O/orbit-test"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_cliff_rim_vram_v256.c" -ldl -o "$O/vram-test"
gcc -O2 -I"$QA/.toolchain" "$QA/tests/psx_endurance_v233.c" -ldl -o "$O/endurance-test"
for k in base new marker omit vram;do D="$O/$k";(cd "$D";make -j1 disc);off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 for f in exe cue;do
  [[ ( "$k" == marker || "$k" == omit ) && "$f" == cue ]]&&continue
  S="$D/build/malice-calibration.$f"
  run(){ local T="$D/build/$1";shift;mkdir -p "$T/build/bios";(cd "$T";timeout 900 stdbuf -o0 "$1" "$CORE" "$S" "$off" "${@:2}" >trace.log 2>&1);}
  case "$k" in
   base)run "full-v256-$f" "$O/full-test";run "endurance-v256-$f" "$O/endurance-test" 0x75bcd15;run "cliffpalette-v256-$f" "$O/orbit-test" cliffpalette;;
   new|marker|omit)run "full-v257-$f" "$O/full-test";run "cliffpalette-v257-$f" "$O/orbit-test" cliffpalette
    if [[ "$k" == new ]];then run "endurance-v257-$f" "$O/endurance-test" 0x75bcd15;fi;;
   vram)V=$("$D/.toolchain/sdk/PSn00bSDK-0.24-Linux/bin/mipsel-none-elf-nm" "$D/build/malice-calibration.elf"|awk '$3=="cliffpatchvram"{print $1}');run "vr-v257-$f" "$O/vram-test" cliffrimvram "$V";;
  esac
 done
done
python "$P/tests/check_terrace_patch_v257.py" "$O/base" "$O/new" "$O/marker" "$O/omit" "$O/vram"

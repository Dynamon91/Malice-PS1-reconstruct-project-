#!/usr/bin/env bash
# Requires the separately archived v0.282 source/build, PSn00bSDK 0.24,
# and PCSX-ReARMed libretro. Current source includes no original ROM.
set -euo pipefail
B=$(realpath "${1:?v0.282 baseline checkout}"); P=$(realpath "${2:?v0.283 candidate checkout}"); O=$(realpath -m "${3:?empty work path}"); test ! -e "$O"; mkdir -p "$O"
CORE=$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")
for k in base new trial old-marker new-marker vram;do
 D="$O/$k";mkdir "$D";S="$P"; [[ "$k" == base || "$k" == old-marker || "$k" == trial ]]&&S="$B"
 cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D/"; ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain"
done
python "$P/tools/make_eye_reflection_v283.py" "$O/trial" 1
python "$P/tests/make_eye_proportion_marker_v226.py" "$O/base" "$O/new" "$O/old-marker" "$O/new-marker"
(cd "$O/vram";patch -p1 < "$P/tests/lid_vram_v236.patch")
gcc -O0 -I "$P/.toolchain" "$P/tests/psx_skull_camera_v282.c" -ldl -lm -o "$O/full-test"
gcc -O0 -I "$P/.toolchain" "$P/tests/day_lid_angle16_harness.c" -ldl -o "$O/phase-test"
gcc -O0 -I "$P/.toolchain" "$P/tests/day_lid_vram_harness.c" -ldl -o "$O/vram-test"
gcc -O2 -I "$P/.toolchain" "$P/tests/psx_endurance_v233.c" -ldl -o "$O/endurance-test"
for k in base new trial old-marker new-marker vram;do
 D="$O/$k";(cd "$D";make -j1 disc);off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 for f in exe cue;do
  if [[ "$k" == trial || "$k" == old-marker || "$k" == new-marker ]];then [[ "$f" == exe ]]||continue;fi
  S="$D/build/malice-calibration.$f"
  run(){ local T="$D/build/$1";shift;mkdir -p "$T/build/bios";(cd "$T";timeout 900 stdbuf -o0 "$1" "$CORE" "$S" "$off" "${@:2}" >trace.log 2>&1);}
  if [[ "$k" == vram ]];then A=$(awk '/^ \.bss.lidvram/{if($2~/^0x/)print $2;else{getline;print $1};exit}' "$D/build/calibration.map");run "eye-v283-vram-$f" "$O/vram-test" "$A";continue;fi
  run "eye-v283-phase-$f" "$O/phase-test"
  [[ "$k" != trial ]]||continue
  if [[ "$k" == base ]];then run "full-v282-$f" "$O/full-test";run "endurance-v282-$f" "$O/endurance-test" 0x75bcd15
  else run "eye-v283-full-$f" "$O/full-test"; [[ "$k" != new ]]||run "eye-v283-endurance-$f" "$O/endurance-test" 0x75bcd15;fi
 done
done
python "$P/tests/check_eye_reflection_v283.py" "$O/base" "$O/new" "$O/old-marker" "$O/new-marker" "$O/vram" "$O/trial"

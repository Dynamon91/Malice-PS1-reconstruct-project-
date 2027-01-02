#!/usr/bin/env bash
set -euo pipefail
B="$(realpath "$1")";P="$(realpath "$2")";QA="$(realpath "$3")";O="$(realpath -m "$4")";[[ ! -e "$O" ]];mkdir -p "$O";CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for k in old new old-marker new-marker vram;do D="$O/$k";mkdir "$D";S="$P";[[ "$k" == old || "$k" == old-marker ]]&&S="$B";cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D";ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain";done
python "$P/tests/make_eye_proportion_marker_v226.py" "$O/old" "$O/new" "$O/old-marker" "$O/new-marker"
(cd "$O/vram";patch -p1 < "$P/tests/lid_vram_v236.patch")
for kind in full phase vram;do case $kind in full)F=psx_harness.c;;phase)F=day_lid_angle16_harness.c;;vram)F=day_lid_vram_harness.c;;esac;gcc -O0 -I"$P/.toolchain" "$P/tests/$F" -ldl -o "$O/$kind-test";done;gcc -O2 -I"$QA/.toolchain" "$QA/tests/psx_endurance_v233.c" -ldl -o "$O/endurance-test"
for k in old new old-marker new-marker vram;do D="$O/$k";(cd "$D";make -j1 disc);off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map");for f in exe cue;do [[ "$k" == old-marker || "$k" == new-marker ]]&&[[ "$f" == cue ]]&&continue;S="$D/build/malice-calibration.$f";run(){ local T="$D/build/$1";shift;mkdir -p "$T/build/bios";(cd "$T";stdbuf -o0 "$1" "$CORE" "$S" "$off" "${@:2}" >trace.log 2>&1);};if [[ "$k" == vram ]];then A=$(awk '/^ \.bss.lidvram/{if($2~/^0x/)print $2;else{getline;print $1};exit}' "$D/build/calibration.map");run "eye-v236-vram-$f" "$O/vram-test" "$A";continue;fi
 case "$k" in old)N=full-v235;;new)N=full-v236;;*)N=eye-v236-full;;esac
 run "$N-$f" "$O/full-test";run "eye-v236-phase-$f" "$O/phase-test";if [[ "$k" == new ]];then run "endurance-v236-$f" "$O/endurance-test" 0x75bcd15;fi
 done;done
python "$P/tests/check_eye_silhouette_v236.py" "$O/old" "$O/new" "$O/old-marker" "$O/new-marker" "$O/vram" "$QA"

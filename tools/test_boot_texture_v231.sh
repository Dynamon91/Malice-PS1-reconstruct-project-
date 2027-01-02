#!/usr/bin/env bash
set -euo pipefail
B="$(realpath "$1")";P="$(realpath "$2")";O="$(realpath -m "$3")";[[ ! -e "$O" ]];mkdir -p "$O";CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for k in old new neutral marker vram;do D="$O/$k";mkdir "$D";S="$P";[[ "$k" == old ]]&&S="$B";cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D";ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain";done
python "$P/tests/make_boot_texture_markers_v231.py" "$O/neutral" "$O/marker"
(cd "$O/vram";patch -p1 < "$P/tests/boot_vram_v231.patch")
for kind in full phase vram;do case $kind in full)F=psx_harness.c;;phase)F=day_lid_angle16_harness.c;;vram)F=day_boot_vram_harness.c;;esac;gcc -O0 -I"$P/.toolchain" "$P/tests/$F" -ldl -o "$O/$kind-test";done
cp "$P/tests/psx_harness.c" "$O/wedge-test.c";patch "$O/wedge-test.c" < "$P/tests/wedge_probe_v223.patch";gcc -O0 -I"$P/.toolchain" "$O/wedge-test.c" -ldl -o "$O/wedge-test"
cp "$P/tests/psx_harness.c" "$O/pillar-test.c";patch "$O/pillar-test.c" < "$P/tests/face_pillar_retail_v227.patch";gcc -O0 -I"$P/.toolchain" "$O/pillar-test.c" -ldl -o "$O/pillar-test"
for k in old new neutral marker vram;do D="$O/$k";(cd "$D";make -j1 disc);off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map");for f in exe cue;do [[ "$k" == neutral || "$k" == marker ]]&&[[ "$f" == cue ]]&&continue;S="$D/build/malice-calibration.$f";run(){ local T="$D/build/$1";shift;mkdir -p "$T/build/bios";(cd "$T";stdbuf -o0 "$1" "$CORE" "$S" "$off" "${@:2}" >trace.log 2>&1);};if [[ "$k" == vram ]];then A=$(awk '/^ \.bss.bootvram/{if($2~/^0x/)print $2;else{getline;print $1};exit}' "$D/build/calibration.map");run "boot-v231-vram-$f" "$O/vram-test" "$A";continue;fi
 case "$k" in old)N=full-v230;Q=lock-v230-phase;ver=230;;new)N=full-v231;Q=boot-v231-phase;ver=231;;*)N=boot-v231-full;Q=boot-v231-phase;;esac
 run "$N-$f" "$O/full-test";run "$Q-$f" "$O/phase-test"
 if [[ "$k" == old || "$k" == new ]];then for d in -120 110 -230 250;do run "wedge-v$ver-$d-$f" "$O/wedge-test" firecorridor "$d";done;run "finalpillar-retail-v$ver-$f" "$O/pillar-test" moonfinalpillar;fi
 done;done
python "$P/tests/check_boot_texture_v231.py" "$O/old" "$O/new" "$O/neutral" "$O/marker" "$O/vram"

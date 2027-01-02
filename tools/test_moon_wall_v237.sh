#!/usr/bin/env bash
set -euo pipefail
B="$(realpath "$1")";P="$(realpath "$2")";QA="$(realpath "$3")";O="$(realpath -m "$4")";[[ ! -e "$O" ]];mkdir -p "$O";CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for k in old new old-marker new-marker vram;do D="$O/$k";mkdir "$D";S="$P";[[ "$k" == old || "$k" == old-marker ]]&&S="$B";cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D";ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain";done
python "$P/tests/make_moon_wall_markers_v237.py" "$O/old" "$O/new" "$O/old-marker" "$O/new-marker"
(cd "$O/vram";patch -p1 < "$P/tests/moon_wall_vram_v237.patch")
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/full-test";gcc -O2 -I"$QA/.toolchain" "$QA/tests/psx_endurance_v233.c" -ldl -o "$O/endurance-test"
for k in old new old-marker new-marker vram;do D="$O/$k";(cd "$D";make -j1 disc);off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map");for f in exe cue;do [[ "$k" == old-marker || "$k" == new-marker ]]&&[[ "$f" == cue ]]&&continue;S="$D/build/malice-calibration.$f";run(){ local T="$D/build/$1";shift;mkdir -p "$T/build/bios";(cd "$T";stdbuf -o0 "$1" "$CORE" "$S" "$off" "${@:2}" >trace.log 2>&1);};if [[ "$k" == vram ]];then A=$(awk '/^ \.bss.wallvram/{if($2~/^0x/)print $2;else{getline;print $1};exit}' "$D/build/calibration.map");run "wall-v237-vram-$f" "$O/full-test" moonload "$A";continue;fi
 N=full-v237;[[ "$k" == old ]]&&N=full-v236;run "$N-$f" "$O/full-test";run "moonwall-v237-$f" "$O/full-test" mooncorridor;run "moonload-v237-$f" "$O/full-test" moonload;if [[ "$k" == new ]];then run "endurance-v237-$f" "$O/endurance-test" 0x75bcd15;fi
 done;done
python "$P/tests/check_moon_wall_v237.py" "$O/old" "$O/new" "$O/old-marker" "$O/new-marker" "$O/vram" "$QA"

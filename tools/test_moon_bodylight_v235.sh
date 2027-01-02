#!/usr/bin/env bash
set -euo pipefail
B="$(realpath "$1")";P="$(realpath "$2")";QA="$(realpath "$3")";O="$(realpath -m "$4")";[[ ! -e "$O" ]];mkdir -p "$O";CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for k in old new neutral dark bright;do D="$O/$k";mkdir "$D";S="$P";[[ "$k" == old ]]&&S="$B";cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D";ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain";done
python "$P/tests/make_bodylight_markers_v235.py" "$O/neutral" "$O/dark" "$O/bright"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/full-test";gcc -O2 -I"$QA/.toolchain" "$QA/tests/psx_endurance_v233.c" -ldl -o "$O/endurance-test"
for k in old new neutral dark bright;do D="$O/$k";(cd "$D";make -j1 disc);off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map");for f in exe cue;do [[ "$k" == neutral || "$k" == dark || "$k" == bright ]]&&[[ "$f" == cue ]]&&continue;S="$D/build/malice-calibration.$f";run(){ local T="$D/build/$1";shift;mkdir -p "$T/build/bios";(cd "$T";stdbuf -o0 "$1" "$CORE" "$S" "$off" "${@:2}" >trace.log 2>&1);};N=full-v235;[[ "$k" == old ]]&&N=full-v234;run "$N-$f" "$O/full-test";if [[ "$k" == old ]];then run "moonhead-v234-$f" "$O/full-test" mooncorridor;else run "moonbody-v235-$f" "$O/full-test" mooncorridor;fi;if [[ "$k" == new ]];then run "endurance-v235-$f" "$O/endurance-test" 0x75bcd15;fi;done;done
python "$P/tests/check_moon_bodylight_v235.py" "$O/old" "$O/new" "$O/neutral" "$O/dark" "$O/bright" "$QA"

#!/usr/bin/env bash
set -euo pipefail
B="$(realpath "$1")";P="$(realpath "$2")";QA="$(realpath "$3")";O="$(realpath -m "$4")";[[ ! -e "$O" ]];mkdir -p "$O";CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for k in old new oldmark newmark;do D="$O/$k";mkdir "$D";S="$P";[[ "$k" == old* ]]&&S="$B";cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D";ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain";done
python "$P/tests/make_escort_fan_markers_v246.py" "$O/oldmark" "$O/newmark"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/full-test";gcc -O0 -I"$P/.toolchain" "$P/tests/psx_escort_body_v244.c" -ldl -o "$O/body-test";gcc -O2 -I"$QA/.toolchain" "$QA/tests/psx_endurance_v233.c" -ldl -o "$O/endurance-test"
for k in old new oldmark newmark;do D="$O/$k";(cd "$D";make -j1 disc);off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map");for f in exe cue;do [[ "$k" == *mark ]]&&[[ "$f" == cue ]]&&continue;S="$D/build/malice-calibration.$f";run(){ local T="$D/build/$1";shift;mkdir -p "$T/build/bios";(cd "$T";stdbuf -o0 "$1" "$CORE" "$S" "$off" "${@:2}" >trace.log 2>&1);};v=246;[[ "$k" == old ]]&&v=245;run "fan-v246-$f" "$O/full-test" escortactor;run "full-v$v-$f" "$O/full-test";run "body-v$v-$f" "$O/body-test" escortnpcwall;if [[ "$k" == old || "$k" == new ]];then run "endurance-v$v-$f" "$O/endurance-test" 0x75bcd15;fi;done;done
python "$P/tests/check_escort_fan_v246.py" "$O/old" "$O/new" "$O/oldmark" "$O/newmark"

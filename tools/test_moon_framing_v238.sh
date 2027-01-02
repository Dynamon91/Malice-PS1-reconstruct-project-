#!/usr/bin/env bash
set -euo pipefail
B="$(realpath "$1")";P="$(realpath "$2")";QA="$(realpath "$3")";O="$(realpath -m "$4")";[[ ! -e "$O" ]];mkdir -p "$O";CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for k in old new;do D="$O/$k";mkdir "$D";S="$P";[[ "$k" == old ]]&&S="$B";cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D";ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain";done
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/full-test";gcc -O0 -I"$P/.toolchain" "$P/tests/psx_mooncam_v238.c" -ldl -o "$O/camera-test";gcc -O2 -I"$QA/.toolchain" "$QA/tests/psx_endurance_v233.c" -ldl -o "$O/endurance-test"
for k in old new;do D="$O/$k";(cd "$D";make -j1 disc);off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map");for f in exe cue;do S="$D/build/malice-calibration.$f";run(){ local T="$D/build/$1";shift;mkdir -p "$T/build/bios";(cd "$T";stdbuf -o0 "$1" "$CORE" "$S" "$off" "${@:2}" >trace.log 2>&1);};v=238;[[ "$k" == old ]]&&v=237;run "full-v$v-$f" "$O/full-test";run "moonload-v$v-$f" "$O/full-test" moonload;run "mooncam-proof-v238-$f" "$O/camera-test" mooncorridor;if [[ "$k" == new ]];then run "endurance-v238-$f" "$O/endurance-test" 0x75bcd15;fi;done;done
python "$P/tests/check_moon_framing_v238.py" "$O/old" "$O/new" "$QA"

#!/usr/bin/env bash
# Usage: baseline-v250 candidate-v251 QA-v233 new-output-dir
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; QA="$(realpath "$3")"; O="$(realpath -m "$4")"
[[ ! -e "$O" ]]; mkdir -p "$O"; CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for k in old new marker-old marker-new diag-old diag-new; do
 D="$O/$k";mkdir "$D";S="$P"; [[ "$k" == *old ]] && S="$B"
 cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D"; ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain"
done
python "$P/tests/make_escort_root_shape_markers_v251.py" "$O/marker-old" "$O/marker-new"
for k in old new;do (cd "$O/diag-$k";patch -p1 <"$P/tests/escort_root_probe_${k}_v251.patch");done
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/full-test"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_escort_root_probe_v251.c" -ldl -o "$O/probe-test"
gcc -O2 -I"$QA/.toolchain" "$QA/tests/psx_endurance_v233.c" -ldl -o "$O/endurance-test"
for k in old new marker-old marker-new diag-old diag-new;do
 D="$O/$k";(cd "$D";make -j1 disc);off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 for f in exe cue;do
  [[ "$k" == marker-* && "$f" == cue ]] && continue
  S="$D/build/malice-calibration.$f"
  run(){ local T="$D/build/$1";shift;mkdir -p "$T/build/bios";(cd "$T";timeout 900 stdbuf -o0 "$1" "$CORE" "$S" "$off" "${@:2}" >trace.log 2>&1);}
  case "$k" in
   old) run "full-v250-$f" "$O/full-test";run "root-v250-$f" "$O/full-test" escortactor;run "endurance-v250-$f" "$O/endurance-test" 0x75bcd15;;
   new|marker-*) run "full-v251-$f" "$O/full-test";run "root-v251-$f" "$O/full-test" escortactor
    if [[ "$k" == new ]];then run "endurance-v251-$f" "$O/endurance-test" 0x75bcd15;run "probe-v251-$f" "$O/probe-test" escortrootprobe;fi;;
   diag-*) V=$("$D/.toolchain/sdk/PSn00bSDK-0.24-Linux/bin/mipsel-none-elf-nm" "$D/build/malice-calibration.elf"|awk '$3=="actorwall"{print $1}');[[ -n "$V" ]]
    run "probe-v251-$f" "$O/probe-test" escortrootprobe "$V";if [[ "$k" == diag-new ]];then run "grid-v251-$f" "$O/probe-test" escortrootgrid "$V";fi;;
  esac
 done
done
python "$P/tests/check_escort_root_clearance_v251.py" "$O/old" "$O/new" "$O/marker-old" "$O/marker-new" "$O/diag-old" "$O/diag-new"

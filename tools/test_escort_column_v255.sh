#!/usr/bin/env bash
# usage: v254 baseline, v255 candidate, v233 QA checkout, new output dir
set -euo pipefail
B="$(realpath "$1")";P="$(realpath "$2")";QA="$(realpath "$3")";O="$(realpath -m "$4")";[[ ! -e "$O" ]];mkdir "$O"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for k in base new marker-old marker-new diag-old diag-new;do D="$O/$k";mkdir "$D";S="$P"; [[ "$k" == base || "$k" == *old ]]&&S="$B";cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D";ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain";done
for k in old new;do (cd "$O/marker-$k";patch -p1 <"$P/tests/column_marker_$k-v255.patch");(cd "$O/diag-$k";patch -p1 <"$P/tests/column_body_$k-v255.patch");done
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/full-test"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_escort_column_probe_v255.c" -ldl -o "$O/column-test"
gcc -O2 -I"$QA/.toolchain" "$QA/tests/psx_endurance_v233.c" -ldl -o "$O/endurance-test"
for k in base new marker-old marker-new diag-old diag-new;do D="$O/$k";(cd "$D";make -j1 disc);off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 for f in exe cue;do
  [[ "$k" == marker-* && "$f" == cue ]]&&continue
  S="$D/build/malice-calibration.$f"
  run(){ local T="$D/build/$1";shift;mkdir -p "$T/build/bios";(cd "$T";timeout 900 stdbuf -o0 "$1" "$CORE" "$S" "$off" "${@:2}" >trace.log 2>&1);}
  case "$k" in
   base)run "full-v254-$f" "$O/full-test";run "root-v254-$f" "$O/full-test" escortactor;run "endurance-v254-$f" "$O/endurance-test" 0x75bcd15;;
   new|marker-*)run "full-v255-$f" "$O/full-test";run "root-v255-$f" "$O/full-test" escortactor
    if [[ "$k" == new ]];then run "endurance-v255-$f" "$O/endurance-test" 0x75bcd15;run "column5-v255-$f" "$O/column-test" escortcolumnprobe;fi;;
   diag-*)V=$("$D/.toolchain/sdk/PSn00bSDK-0.24-Linux/bin/mipsel-none-elf-nm" "$D/build/malice-calibration.elf"|awk '$3=="columnbody"{print $1}');run "column5-v255-$f" "$O/column-test" escortcolumnprobe "$V";;
  esac
 done
done
python "$P/tests/check_escort_column_v255.py" "$O/base" "$O/new" "$O/marker-old" "$O/marker-new" "$O/diag-old" "$O/diag-new"

#!/usr/bin/env bash
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for kind in old new diag;do
 D="$O/$kind";mkdir "$D";S="$P";[[ "$kind" == old ]]&&S="$B"
 cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D"
 ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain"
 if [[ "$kind" == diag ]];then (cd "$D";patch -p1 < "$P/tests/wedge_diag_v223.patch");fi
 (cd "$D";make -j1 disc)
 off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 gcc -O0 -I"$D/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$D/full-test"
 if [[ "$kind" != old ]];then
  (cd "$D";patch -p1 < "$P/tests/wedge_probe_v223.patch")
  gcc -O0 -I"$D/.toolchain" "$D/tests/psx_harness.c" -ldl -o "$D/probe-test"
 fi
 for fmt in exe cue;do
  if [[ "$kind" != diag ]];then
   ver=223;[[ "$kind" == old ]]&&ver=222
   T="$D/build/full-v$ver-$fmt";mkdir -p "$T/build/bios";(cd "$T";stdbuf -o0 "$D/full-test" "$CORE" "$D/build/malice-calibration.$fmt" "$off" >trace.log 2>&1)
  fi
  if [[ "$kind" != old ]];then
   arg=();[[ "$kind" == diag ]]&&arg+=("$(awk '/^ \.bss.wedgeprobe/{getline; print $1;exit}' "$D/build/calibration.map")")
   for delta in -120 110 -230 250;do
    T="$D/build/wedge-guard-$delta-$fmt";mkdir -p "$T/build/bios";(cd "$T";stdbuf -o0 "$D/probe-test" "$CORE" "$D/build/malice-calibration.$fmt" "$off" firecorridor "$delta" "${arg[@]}" >trace.log 2>&1)
   done
  fi
 done
done
python "$P/tests/check_wedge_v223.py" "$O/old" "$O/new" "$O/diag"

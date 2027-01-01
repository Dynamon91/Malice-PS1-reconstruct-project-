#!/usr/bin/env bash
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for v in before after;do
 S="$B";[[ "$v" == after ]]&&S="$P"
 for kind in retail diag;do
  D="$O/$v-$kind";mkdir "$D";cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D"
  ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain"
  if [[ "$kind" == retail ]];then gcc -O0 -I"$D/.toolchain" "$D/tests/psx_harness.c" -ldl -o "$D/main-test";fi
  (cd "$D";patch -p1 < "$P/tests/finalpillar_route_${v}_v214.patch")
  if [[ "$kind" == diag ]];then
   (cd "$D";patch -p1 < "$P/tests/finalpillar_diag_${v}_v214.patch";patch -p1 < "$P/tests/finalpillar_probe_${v}_v214.patch")
  fi
  gcc -O0 -I"$D/.toolchain" "$D/tests/psx_harness.c" -ldl -o "$D/probe-test"
  (cd "$D";make -j1 disc)
  off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
  for f in exe cue;do
   if [[ "$kind" == retail ]];then
    for mode in full moonhazard moonhazardclose moonpinknear moonpinkfast;do
     T="$D/build/$mode-$f";mkdir -p "$T/build/bios";args=();[[ "$mode" != full ]]&&args=("$mode")
     (cd "$T";stdbuf -o0 "$D/main-test" "$CORE" "$D/build/malice-calibration.$f" "$off" "${args[@]}" >trace.log 2>&1)
    done
    T="$D/build/finalpillar-jump-$f"
   else T="$D/build/finalpillar-samples-$f";fi
   mkdir -p "$T/build/bios";(cd "$T";stdbuf -o0 "$D/probe-test" "$CORE" "$D/build/malice-calibration.$f" "$off" moonfinalpillar >trace.log 2>&1)
  done
  if [[ "$kind" == diag ]];then
   (cd "$D";patch -p1 < "$P/tests/finalpillar_near_${v}_v214.patch")
   gcc -O0 -I"$D/.toolchain" "$D/tests/psx_harness.c" -ldl -o "$D/near-test"
   for f in exe cue;do T="$D/build/finalpillar-near2-samples-$f";mkdir -p "$T/build/bios";(cd "$T";stdbuf -o0 "$D/near-test" "$CORE" "$D/build/malice-calibration.$f" "$off" moonfinalpillar >trace.log 2>&1);done
  fi
 done
done
python "$P/tests/check_finalpillar_v214.py" "$O/before-retail" "$O/after-retail" "$O/before-diag" "$O/after-diag"

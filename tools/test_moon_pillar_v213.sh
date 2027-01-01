#!/usr/bin/env bash
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/harness"
for d in old new;do
 D="$O/$d";mkdir "$D"; [[ "$d" == old ]] && S="$B" || S="$P"
 cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D"
 ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain"
 (cd "$D"; make -j1 disc)
 off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 for f in exe cue;do
  for mode in full moonhazard-pace moonhazardclose-pace moonpinknear moonpinkfast;do
   T="$D/build/$mode-$f";mkdir -p "$T/build/bios";args=()
   [[ "$mode" != full ]] && args=("${mode%-pace}")
   (cd "$T";stdbuf -o0 "$O/harness" "$CORE" "$D/build/malice-calibration.$f" "$off" "${args[@]}" >trace.log 2>&1)
  done
 done
done
D="$O/marker";mkdir "$D";cp -a "$P"/{src,tests,tools,Makefile,disc.xml} "$D"
ln -s "$(realpath "$P/.toolchain")" "$D/.toolchain"
(cd "$D";patch -p1 < "$P/tests/pillar_marker_v213.patch";make -j1 disc)
off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
for mode in full moonhazard-pace moonhazardclose-pace moonpinknear moonpinkfast;do
 T="$D/build/$mode-exe";mkdir -p "$T/build/bios";args=()
 [[ "$mode" != full ]] && args=("${mode%-pace}")
 (cd "$T";stdbuf -o0 "$O/harness" "$CORE" "$D/build/malice-calibration.exe" "$off" "${args[@]}" >trace.log 2>&1)
done
python "$P/tests/check_moon_pillar_v213.py" "$O/old" "$O/new" "$O/marker"
D="$O/atlasdiag";mkdir "$D";cp -a "$P"/{src,tests,tools,Makefile,disc.xml} "$D"
ln -s "$(realpath "$P/.toolchain")" "$D/.toolchain"
(cd "$D";patch -p1 < "$P/tests/pillar_atlas_v213.patch";make -j1 disc)
off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
addr=$("$D/.toolchain/sdk/PSn00bSDK-0.24-Linux/bin/mipsel-none-elf-nm" "$D/build/malice-calibration.elf" | awk '/ pillarvram$/{print $1;exit}')
test -n "$addr"
for f in exe cue;do
 T="$D/build/moonload-$f";mkdir -p "$T/build/bios"
 (cd "$T";stdbuf -o0 "$O/harness" "$CORE" "$D/build/malice-calibration.$f" "$off" moonload "$addr" >trace.log 2>&1)
 grep -E 'MOONLOAD|PINKVRAM' "$T/trace.log"
done

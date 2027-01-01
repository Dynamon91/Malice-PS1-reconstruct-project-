#!/usr/bin/env bash
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O";CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for kind in old new old-marker new-marker vram;do
 D="$O/$kind";mkdir "$D";S="$P";[[ "$kind" == old || "$kind" == old-marker ]]&&S="$B"
 cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D"
 ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain"
done
python "$P/tests/make_eye_marker_v224.py" "$O/old" "$O/new" "$O/old-marker" "$O/new-marker"
(cd "$O/vram";patch -p1 < "$P/tests/dayhair_vram_v221.patch")
for kind in old new old-marker new-marker vram;do
 D="$O/$kind";(cd "$D";make -j1 disc)
 off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 gcc -O0 -I"$D/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$D/full-test"
 gcc -O0 -I"$D/.toolchain" "$P/tests/day_hair_light_harness.c" -ldl -o "$D/short-test"
 gcc -O0 -I"$D/.toolchain" "$P/tests/day_hair_vram_harness.c" -ldl -o "$D/vram-test"
 for fmt in exe cue;do
  if [[ "$kind" == vram ]];then
   A=$(awk '/^ \.bss.hairvram/{print $2;exit}' "$D/build/calibration.map");[[ "$A" == 0x* ]]
   T="$D/build/eye-vram-correct-$fmt";mkdir -p "$T/build/bios";(cd "$T";stdbuf -o0 "$D/vram-test" "$CORE" "$D/build/malice-calibration.$fmt" "$off" "$A" >trace.log 2>&1)
   continue
  fi
  [[ "$kind" == *-marker && "$fmt" == cue ]]&&continue
  if [[ "$kind" == old ]];then ver=223;elif [[ "$kind" == new ]];then ver=224;else ver=marker;fi
  T="$D/build/full-v$ver-$fmt";[[ "$ver" == marker ]]&&T="$D/build/eye-v224-full-$fmt"
  mkdir -p "$T/build/bios";(cd "$T";stdbuf -o0 "$D/full-test" "$CORE" "$D/build/malice-calibration.$fmt" "$off" >trace.log 2>&1)
  T="$D/build/eye-v224-short-$fmt";mkdir -p "$T/build/bios";(cd "$T";stdbuf -o0 "$D/short-test" "$CORE" "$D/build/malice-calibration.$fmt" "$off" >trace.log 2>&1)
 done
done
python "$P/tests/check_eye_v224.py" "$O/old" "$O/new" "$O/old-marker" "$O/new-marker"

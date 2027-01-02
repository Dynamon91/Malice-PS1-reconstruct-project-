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
python "$P/tests/make_fringe_marker_v228.py" "$O/old" "$O/new" "$O/old-marker" "$O/new-marker"
(cd "$O/vram";patch -p1 < "$P/tests/lid_vram_v225.patch")
for kind in old new old-marker new-marker vram;do
 D="$O/$kind";(cd "$D";make -j1 disc)
 off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 gcc -O0 -I"$D/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$D/full-test"
 gcc -O0 -I"$D/.toolchain" "$P/tests/day_lid_angle16_harness.c" -ldl -o "$D/phase-test"
 gcc -O0 -I"$D/.toolchain" "$P/tests/day_lid_vram_harness.c" -ldl -o "$D/vram-test"
 for fmt in exe cue;do
  if [[ "$kind" == vram ]];then
   A=$(awk '/^ \.bss.lidvram/{print $2;exit}' "$D/build/calibration.map");[[ "$A" == 0x* ]]
   T="$D/build/fringe-vram-$fmt";mkdir -p "$T/build/bios";(cd "$T";stdbuf -o0 "$D/vram-test" "$CORE" "$D/build/malice-calibration.$fmt" "$off" "$A" >trace.log 2>&1)
   continue
  fi
  [[ "$kind" == *-marker && "$fmt" == cue ]]&&continue
  if [[ "$kind" == old ]];then ver=227;elif [[ "$kind" == new ]];then ver=228;else ver=marker;fi
  T="$D/build/full-v$ver-$fmt";[[ "$ver" == 227 ]]&&T="$D/build/face-v227-full-$fmt";[[ "$ver" == marker ]]&&T="$D/build/fringe-v228-full-$fmt"
  mkdir -p "$T/build/bios";(cd "$T";stdbuf -o0 "$D/full-test" "$CORE" "$D/build/malice-calibration.$fmt" "$off" >trace.log 2>&1)
  T="$D/build/fringe-v228-phase-$fmt";[[ "$ver" == 227 ]]&&T="$D/build/face-v227-phase-$fmt";mkdir -p "$T/build/bios";(cd "$T";stdbuf -o0 "$D/phase-test" "$CORE" "$D/build/malice-calibration.$fmt" "$off" >trace.log 2>&1)
 done
done
python "$P/tests/check_fringe_v228.py" "$O/old" "$O/new" "$O/old-marker" "$O/new-marker" "$O/vram"

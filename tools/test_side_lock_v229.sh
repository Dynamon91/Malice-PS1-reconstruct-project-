#!/usr/bin/env bash
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O";CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for kind in old new old-marker new-marker pillar wedge vram;do
 D="$O/$kind";mkdir "$D";S="$P";[[ "$kind" == old || "$kind" == old-marker ]]&&S="$B"
 cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D"
 ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain"
done
python "$P/tests/make_lock_marker_v229.py" "$O/old" "$O/new" "$O/old-marker" "$O/new-marker"
(cd "$O/pillar";patch -p1 < "$P/tests/finalpillar_diag_after_v214.patch")
(cd "$O/wedge";patch -p1 < "$P/tests/wedge_diag_v223.patch")
(cd "$O/vram";patch -p1 < "$P/tests/lid_vram_v225.patch")
for k in retail diag near;do
 T="$O/pillar-$k.c";cp "$P/tests/psx_harness.c" "$T";patch "$T" < "$P/tests/face_pillar_${k}_v227.patch"
 gcc -O0 -I"$P/.toolchain" "$T" -ldl -o "$O/pillar-$k-test"
done
T="$O/wedge-probe.c";cp "$P/tests/psx_harness.c" "$T";patch "$T" < "$P/tests/wedge_probe_v223.patch";gcc -O0 -I"$P/.toolchain" "$T" -ldl -o "$O/wedge-test"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/full-test"
gcc -O0 -I"$P/.toolchain" "$P/tests/day_lid_angle16_harness.c" -ldl -o "$O/phase-test"
gcc -O0 -I"$P/.toolchain" "$P/tests/day_lid_vram_harness.c" -ldl -o "$O/vram-test"
for kind in old new old-marker new-marker pillar wedge vram;do
 D="$O/$kind";(cd "$D";make -j1 disc)
 off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 for fmt in exe cue;do
  [[ "$kind" == *-marker && "$fmt" == cue ]]&&continue
  S="$D/build/malice-calibration.$fmt"
  run(){ local T="$D/build/$1";shift;mkdir -p "$T/build/bios";(cd "$T";stdbuf -o0 "$1" "$CORE" "$S" "$off" "${@:2}" >trace.log 2>&1);}
  if [[ "$kind" == pillar ]];then
    run "finalpillar-direct-v229-$fmt" "$O/pillar-diag-test" moonfinalpillar
    run "finalpillar-near-v229-$fmt" "$O/pillar-near-test" moonfinalpillar
  elif [[ "$kind" == wedge ]];then
    A=$(awk '/^ \.bss.wedgeprobe/{if($2~/^0x/)print $2;else{getline;print $1};exit}' "$D/build/calibration.map")
    [[ "$A" == 0x* ]]
    for delta in -120 110 -230 250;do run "wedge-v229-$delta-$fmt" "$O/wedge-test" firecorridor "$delta" "$A";done
  elif [[ "$kind" == vram ]];then
    A=$(awk '/^ \.bss.lidvram/{if($2~/^0x/)print $2;else{getline;print $1};exit}' "$D/build/calibration.map")
    [[ "$A" == 0x* ]]
    run "lock-vram-$fmt" "$O/vram-test" "$A"
  else
    if [[ "$kind" == old ]];then
     N="full-v228-$fmt";Q="fringe-v228-phase-$fmt"
    elif [[ "$kind" == new ]];then N="full-v229-$fmt";Q="side-v229-phase-$fmt"
    else N="side-v229-full-$fmt";Q="side-v229-phase-$fmt";fi
    run "$N" "$O/full-test";run "$Q" "$O/phase-test"
    if [[ "$kind" == old || "$kind" == new ]];then
      ver=229;[[ "$kind" == old ]]&&ver=227
      run "finalpillar-retail-v$ver-$fmt" "$O/pillar-retail-test" moonfinalpillar
      for delta in -120 110 -230 250;do run "wedge-v$ver-$delta-$fmt" "$O/wedge-test" firecorridor "$delta";done
    fi
  fi
 done
done
python "$P/tests/check_side_lock_v229.py" "$O/old" "$O/new" "$O/old-marker" "$O/new-marker" "$O/wedge" "$O/pillar" "$O/old" "$O/old" "$O/old" "$O/vram"

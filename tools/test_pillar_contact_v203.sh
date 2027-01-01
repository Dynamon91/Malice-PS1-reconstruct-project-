#!/usr/bin/env bash
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")";SDK="$(realpath "$P/.toolchain/sdk/PSn00bSDK-0.24-Linux")"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/harness"
for d in old new omit diag-old diag-new;do
 D="$O/$d";mkdir "$D"; [[ "$d" == old || "$d" == diag-old ]] && S="$B" || S="$P"
 cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D"
 ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain"
 if [[ "$d" == omit ]];then
 python - "$D/src/moon_scene.h" <<'PY2'
from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text();i=s.index('/* C1560 shows dark carved vertical masonry');j=s.index('static void moon_ruin_route',i);s=s[:i]+s[j:];t=' moon_ruin_pillar(-930,0,2435);moon_ruin_pillar(-270,-35,2435);moon_ruin_pillar(205,-55,2045);';assert s.count(t)==1
p.write_text(s.replace(t,' /* diagnostic omit only the three carved pillars */'))
PY2
 fi
 if [[ "$d" == diag-* ]];then
  cp "$P/tests/psx_harness.c" "$D/tests/psx_harness.c"
  [[ "$d" == diag-old ]] && patchname=before || patchname=after
  (cd "$D";patch -p1 -i "$P/tests/pillar_contact_${patchname}_v203.patch")
  gcc -O0 -I"$D/.toolchain" "$D/tests/psx_harness.c" -ldl -o "$D/diag-harness"
  if [[ "$d" == diag-new ]];then
   (cd "$D"; patch -p1 -i "$P/tests/pillar_contact_near_angle_v203.patch")
   gcc -O0 -I"$D/.toolchain" "$D/tests/psx_harness.c" -ldl -o "$D/diag-near-angle-harness"
  fi
 fi
 (cd "$D"; make -j1 disc)
 off=$("$SDK/bin/mipsel-none-elf-nm" "$D/build/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
 for f in exe cue;do
  for mode in full moonruin2 moonpillarallfast;do
   if [[ "$d" == diag-* && "$mode" != moonpillarallfast ]];then continue;fi
   T="$D/build/$mode-$f";mkdir -p "$T/build/bios";args=();h="$O/harness"
   [[ "$mode" == moonruin2 ]] && args=(moonruin)
   [[ "$mode" == moonpillarallfast ]] && args=(moonpillarallfast)
   [[ "$d" == diag-* ]] && h="$D/diag-harness"
   (cd "$T";stdbuf -o0 "$h" "$CORE" "$D/build/malice-calibration.$f" "$off" "${args[@]}" >trace.log 2>&1)
  done
  if [[ "$d" == diag-new ]];then
   T="$D/build/moonpillarallnearangle-$f";mkdir -p "$T/build/bios"
   (cd "$T";stdbuf -o0 "$D/diag-near-angle-harness" "$CORE" "$D/build/malice-calibration.$f" "$off" moonpillarallfast >trace.log 2>&1)
  fi
 done
done
python "$P/tests/check_pillar_contact_v203.py" "$O/old" "$O/new" "$O/omit" "$O/diag-old" "$O/diag-new"

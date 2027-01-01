#!/usr/bin/env bash
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")";SDK="$(realpath "$P/.toolchain/sdk/PSn00bSDK-0.24-Linux")"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/harness"
for d in old new omit diag;do
 D="$O/$d";mkdir "$D"; [[ "$d" == old || "$d" == omit ]] && S="$B" || S="$P"
 cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D"
 ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain"
 if [[ "$d" == omit ]];then
 python - "$D/src/moon_scene.h" <<'PY2'
from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text();i=s.index('static void moon_pink_draw');j=s.index('static void moon_hazard_draw',i);p.write_text((s[:i]+s[j:]).replace(' moon_pink_draw();moon_hazard_draw();',' moon_hazard_draw();'))
PY2
 fi
 if [[ "$d" == diag ]];then (cd "$D";patch -p1 -i "$P/tests/pink_atlas_v204.patch");fi
 (cd "$D"; make -j1 disc)
 off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 for f in exe cue;do
  if [[ "$d" == diag ]];then
   T="$D/build/moonload-vram-$f";mkdir -p "$T/build/bios"
   addr=$("$SDK/bin/mipsel-none-elf-nm" "$D/build/malice-calibration.elf"|awk '$3=="pinkvram"{print $1}')
   (cd "$T";stdbuf -o0 "$O/harness" "$CORE" "$D/build/malice-calibration.$f" "$off" moonload "$addr" >trace.log 2>&1)
   continue
  fi
  for mode in full moonpinknear moonpinkfast moonpinkcenter2 moonload2;do
   [[ "$d" == omit && "$mode" == moonload2 ]] && continue
   T="$D/build/$mode-$f";mkdir -p "$T/build/bios";args=()
   case "$mode" in moonpinknear|moonpinkfast) args=("$mode");; moonpinkcenter2) args=(moonpinkcenter);; moonload2) args=(moonload);; esac
   (cd "$T";stdbuf -o0 "$O/harness" "$CORE" "$D/build/malice-calibration.$f" "$off" "${args[@]}" >trace.log 2>&1)
  done
 done
done
python "$P/tests/check_moon_pink_v204.py" "$O/old" "$O/new" "$O/omit" "$O/diag"

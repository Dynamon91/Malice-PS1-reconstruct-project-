#!/usr/bin/env bash
# Native scenic waterfall/controller/actor-visibility and flow verification.
# Arguments: v186, v187 clean checkouts and fresh probe output directory.
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O"
SDK="$(realpath "$P/.toolchain/sdk/PSn00bSDK-0.24-Linux")"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
gcc -O0 -I"$P/.toolchain" "$P/tests/day_cap_harness.c" -ldl -o "$O/cap-harness"
gcc -O0 -I"$P/.toolchain" "$P/tests/day_waterfall_harness.c" -ldl -o "$O/flow-harness"
gcc -O2 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/full-harness"
for d in "$B" "$P";do (cd "$d"; make -j2 disc);done
for side in omit actor-old actor-new;do
 D="$O/$side";mkdir "$D"; [[ "$side" == actor-old ]] && S="$B" || S="$P"
 cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D"
 ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain"
 python - "$D/src/day_scene.h" "$side" <<'PY'
from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text()
if sys.argv[2]=='omit':
 a=' if(!day_waterfall_ready)day_waterfall_load();'
 assert s.count(a)==1
 s=s.replace(a,a+'return; /* diagnostic: render omission only */')
else:
 i=s.index('static void day_render(void)')
 a=' alice_draw();'
 assert s[i:].count(a)==1
 s=s[:i]+s[i:].replace(a,' if(day_intro_tick||player.x<610||player.z<590||player.z>650||day_invited)alice_draw(); /* local shore actor omission only */',1)
p.write_text(s)
PY
 (cd "$D"; make -j2 disc)
done
for d in "$B" "$P" "$O/omit" "$O/actor-old" "$O/actor-new";do
 off=$("$SDK/bin/mipsel-none-elf-nm" "$d/build/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
 for f in exe cue;do
  for mode in daycap flow full;do
   [[ "$mode" == full && "$d" == "$O"/* ]] && continue
   [[ "$mode" == flow && "$d" == "$O"/actor-* ]] && continue
   T="$d/build/$mode-$f";[[ ! -e "$T" ]] || { echo "Probe exists: $T";exit 1; }
   mkdir -p "$T/build/bios"
   case "$mode" in daycap) h=cap;;flow) h=flow;;full) h=full;;esac
   (cd "$T";stdbuf -o0 "$O/$h-harness" "$CORE" "$d/build/malice-calibration.$f" "$off" >trace.log 2>&1)
   if [[ "$mode" == full ]];then cp "$T/trace.log" "$d/build/test-$f.log";fi
  done
 done
done
python "$P/tests/check_day_waterfall_v187.py" "$B" "$P" "$O/omit" "$O/actor-old" "$O/actor-new"

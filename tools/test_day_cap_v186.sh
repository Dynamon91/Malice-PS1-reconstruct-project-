#!/usr/bin/env bash
# Native cap mesh/controls and actual renderer-omission reproduction.
# Arguments: v185, v186 clean checkouts and fresh probe output directory.
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O"
SDK="$(realpath "$P/.toolchain/sdk/PSn00bSDK-0.24-Linux")"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
gcc -O0 -I"$P/.toolchain" "$P/tests/day_cap_harness.c" -ldl -o "$O/cap-harness"
gcc -O2 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/full-harness"
for d in "$B" "$P";do
 (cd "$d"; make -j2 disc)
done
for side in old new;do
 D="$O/omit-$side";mkdir "$D"; [[ "$side" == old ]] && S="$B" || S="$P"
 cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D"
 ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain"
 python - "$D/src/day_scene.h" "$side" <<'PY'
from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text()
a,b=('static void day_mush(void){','static void day_mush(void){if(player.z<=1700)return;') if sys.argv[2]=='old' else (' day_mush_near();',' /* omission diagnostic: cap drawing only */')
assert s.count(a)==1
p.write_text(s.replace(a,b))
PY
 (cd "$D"; make -j2 disc)
done
for d in "$B" "$P" "$O/omit-old" "$O/omit-new";do
 off=$("$SDK/bin/mipsel-none-elf-nm" "$d/build/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
 for f in exe cue;do
  for mode in daycap full;do
   [[ "$mode" == full && "$d" == "$O"/omit-* ]] && continue
   T="$d/build/$mode-$f";[[ ! -e "$T" ]] || { echo "Probe exists: $T";exit 1; }
   mkdir -p "$T/build/bios"
   if [[ "$mode" == daycap ]];then
    (cd "$T";stdbuf -o0 "$O/cap-harness" "$CORE" "$d/build/malice-calibration.$f" "$off" >trace.log 2>&1)
   else
    (cd "$T";stdbuf -o0 "$O/full-harness" "$CORE" "$d/build/malice-calibration.$f" "$off" >trace.log 2>&1)
    cp "$T/trace.log" "$d/build/test-$f.log"
   fi
  done
 done
done
python "$P/tests/check_day_cap_v186.py" "$B" "$P" "$O/omit-old" "$O/omit-new"

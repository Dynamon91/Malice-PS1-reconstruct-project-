#!/usr/bin/env bash
# Native ride caption signed controller path, actual band omission.
# Arguments: v189, v190 clean checkouts and fresh probe output directory.
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O"
SDK="$(realpath "$P/.toolchain/sdk/PSn00bSDK-0.24-Linux")"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
cp "$P/src/day_ride_font.h" "$O/expected.h"
(cd "$P";python tools/make_day_ride_font.py)
cmp "$P/src/day_ride_font.h" "$O/expected.h"
gcc -O0 -I"$P/.toolchain" "$P/tests/day_ride_caption_harness.c" -ldl -o "$O/caption-harness"
gcc -O2 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/full-harness"
for d in "$B" "$P";do (cd "$d"; make -j2 disc);done
for side in old new;do
 D="$O/omit-$side";mkdir "$D"; [[ "$side" == old ]] && S="$B" || S="$P"
 cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D"
 ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain"
 python - "$D/src/day_scene.h" <<'PY'
from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text();q='static void day_dialog_draw(void){';assert s.count(q)==1
p.write_text(s.replace(q,q+'if(day_page==4)return; /* only invitation render omitted */'))
PY
 (cd "$D"; make -j2 disc)
done
for d in "$B" "$P" "$O/omit-old" "$O/omit-new";do
 off=$("$SDK/bin/mipsel-none-elf-nm" "$d/build/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
 for f in exe cue;do
  for mode in ride-caption full;do
   [[ "$mode" == full && "$d" == "$O"/omit-* ]] && continue
   T="$d/build/$mode-$f";[[ ! -e "$T" ]] || { echo "Probe exists: $T";exit 1; }
   mkdir -p "$T/build/bios"; [[ "$mode" == ride-caption ]] && h=caption || h=full
   (cd "$T";stdbuf -o0 "$O/$h-harness" "$CORE" "$d/build/malice-calibration.$f" "$off" >trace.log 2>&1)
  done
 done
done
python "$P/tests/check_ride_caption_v190.py" "$B" "$P" "$O/omit-old" "$O/omit-new"

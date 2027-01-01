#!/usr/bin/env bash
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O"
SDK="$(realpath "$P/.toolchain/sdk/PSn00bSDK-0.24-Linux")"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
gcc -O2 -I"$P/.toolchain" "$P/tests/day_invite_camera_harness.c" -ldl -o "$O/orbit-harness"
gcc -O2 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/full-harness"
for d in "$B" "$P";do (cd "$d"; make -j1 disc);done
for side in old new;do
 D="$O/omit-$side";mkdir "$D"; [[ "$side" == old ]] && S="$B" || S="$P"
 cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D"
 ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain"
 python - "$D/src/day_scene.h" <<'PY2'
from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text();i=s.index('static void day_local_island(');j=s.index(' tpage=day_island_sidepage;',i);q=s.index(' for(int i=0;i<8;i++){\n  int k=(i+1)&7;\n  day_lit_tri((Pos){x,y,z}',i)
s=s[:q]+' /* Diagnostic visual omission of the island caps only. */\n'+s[j:];p.write_text(s)
PY2
 (cd "$D"; make -j1 disc)
done
for d in "$B" "$P" "$O/omit-old" "$O/omit-new";do
 off=$("$SDK/bin/mipsel-none-elf-nm" "$d/build/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
 for f in exe cue;do
  for mode in invite-orbit full island-horizon;do
   m="$mode"; [[ "$mode" != island-horizon && "$d" != "$O/omit-old" ]] && m="${mode}3"
   T="$d/build/$m-$f"; [[ ! -e "$T" ]] || { echo "Probe exists: $T";exit 1; };mkdir -p "$T/build/bios"
   h=orbit;args=(orbit)
   [[ "$mode" == full ]] && { h=full;args=(); }
   [[ "$mode" == island-horizon ]] && { h=full;args=(horizon); }
   (cd "$T";stdbuf -o0 "$O/$h-harness" "$CORE" "$d/build/malice-calibration.$f" "$off" "${args[@]}" >trace.log 2>&1)
  done
 done
done
python "$P/tests/check_island_light_v196.py" "$B" "$P" "$O/omit-old" "$O/omit-new"

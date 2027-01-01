#!/usr/bin/env bash
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O"
SDK="$(realpath "$P/.toolchain/sdk/PSn00bSDK-0.24-Linux")"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
gcc -O2 -I"$P/.toolchain" "$P/tests/day_invite_camera_harness.c" -ldl -o "$O/orbit-harness"
gcc -O2 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/full-harness"
for d in old new actor key;do
 D="$O/$d";mkdir "$D"; [[ "$d" == new ]] && S="$P" || S="$B"
 cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D"
 ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain"
 python - "$D/src/day_scene.h" "$d" <<'PY2'
from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text()
if sys.argv[2]=='actor':
 n=' alice_draw();\n if((day_burst'
 assert s.count(n)==1
 s=s.replace(n,' if(!day_rides||day_riding)alice_draw(); /* diagnostic actor render omission only after landing */\n if((day_burst')
elif sys.argv[2]=='key':
 n='if(!(day_keymask&1)&&coarse_visible(DAY_KEY_X,DAY_KEY_Z,180))'
 assert s.count(n)==1
 s=s.replace(n,'if(!day_rides&&!(day_keymask&1)&&coarse_visible(DAY_KEY_X,DAY_KEY_Z,180))')
p.write_text(s)
PY2
 (cd "$D"; make -j1 disc)
 off=$("$SDK/bin/mipsel-none-elf-nm" "$D/build/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
 for f in exe cue;do
  for mode in invite-orbit full island-horizon;do
   if [[ "$d" == actor || "$d" == key ]] && [[ "$mode" != island-horizon ]];then continue;fi
   m="$mode"; [[ "$d" == old && "$mode" != island-horizon ]] && m="${mode}3"
   T="$D/build/$m-$f";mkdir -p "$T/build/bios"
   h=orbit;args=(orbit)
   [[ "$mode" == full ]] && { h=full;args=(); }
   [[ "$mode" == island-horizon ]] && { h=full;args=(horizon); }
   (cd "$T";stdbuf -o0 "$O/$h-harness" "$CORE" "$D/build/malice-calibration.$f" "$off" "${args[@]}" >trace.log 2>&1)
  done
 done
done
python "$P/tests/check_island_shadow_v197.py" "$O/old" "$O/new" "$O/actor" "$O/key"

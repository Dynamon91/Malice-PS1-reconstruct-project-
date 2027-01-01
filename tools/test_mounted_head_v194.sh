#!/usr/bin/env bash
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O"
SDK="$(realpath "$P/.toolchain/sdk/PSn00bSDK-0.24-Linux")"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
gcc -O2 -I"$P/.toolchain" "$P/tests/day_invite_camera_harness.c" -ldl -o "$O/camera-harness"
gcc -O2 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/full-harness"
for d in "$B" "$P";do (cd "$d"; make -j1 disc);done
for side in old new;do
 D="$O/omit-$side";mkdir "$D"; [[ "$side" == old ]] && S="$B" || S="$P"
 cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D"
 ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain"
 python - "$D/src/day_scene.h" "$side" <<'PY2'
from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text();q='if(day_riding)fly_mounted_head(m,bend);' if sys.argv[2]=='new' else 'if(day_riding)fly_shell(m,head,3,2);'
assert s.count(q)==1;s=s.replace(q,'if(day_riding){} /* mounted head visual omission only */');p.write_text(s)
PY2
 (cd "$D"; make -j1 disc)
done
for d in "$B" "$P" "$O/omit-old" "$O/omit-new";do
 off=$("$SDK/bin/mipsel-none-elf-nm" "$d/build/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
 for f in exe cue;do
  for mode in invite-orbit full;do
   [[ "$mode" == full && "$d" == "$O"/omit-* ]] && continue
   m="$mode"; if [[ "$d" == "$P" || "$d" == "$O/omit-new" ]];then m="${mode}2";elif [[ "$mode" == full ]];then m=full0;else m=invite-orbit4;fi
   T="$d/build/$m-$f"; [[ ! -e "$T" ]] || { echo "Probe exists: $T";exit 1; }
   mkdir -p "$T/build/bios"; h=camera; args=(orbit)
   [[ "$mode" == full ]] && { h=full;args=(); }
   (cd "$T";stdbuf -o0 "$O/$h-harness" "$CORE" "$d/build/malice-calibration.$f" "$off" "${args[@]}" >trace.log 2>&1)
  done
 done
done
python "$P/tests/check_mounted_head_v194.py" "$B" "$P" "$O/omit-old" "$O/omit-new"

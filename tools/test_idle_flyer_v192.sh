#!/usr/bin/env bash
# Native free-hover shape test comparing v191, v192, and explicit omissions.
# Arguments: v191 and v192 clean checkouts and fresh probe output directory.
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O"
SDK="$(realpath "$P/.toolchain/sdk/PSn00bSDK-0.24-Linux")"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
gcc -O2 -I"$P/.toolchain" "$P/tests/day_invite_camera_harness.c" -ldl -o "$O/camera-harness"
gcc -O2 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/full-harness"
for d in "$B" "$P";do (cd "$d"; make -j2 disc);done
for side in old new;do
 D="$O/omit-$side";mkdir "$D"; [[ "$side" == old ]] && S="$B" || S="$P"
 cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D"
 ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain"
 python - "$D/src/day_scene.h" <<'PY2'
from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text();q='day_fly_polys=day_fly_wings=0;day_fly_phase=day_fly_tip_y=day_fly_span=0;day_fly_grip_error=0;';assert s.count(q)==1;s=s.replace(q,q+'if(!day_riding)return; /* visual omission only */');p.write_text(s)
PY2
 (cd "$D"; make -j2 disc)
done
for d in "$B" "$P" "$O/omit-old" "$O/omit-new";do
 off=$("$SDK/bin/mipsel-none-elf-nm" "$d/build/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
 for f in exe cue;do
  for mode in invite-orbit full;do
   [[ "$mode" == full && "$d" == "$O"/omit-* ]] && continue
   m="$mode"; if [[ "$d" == "$P" || "$d" == "$O/omit-new" ]];then m="${mode}4";elif [[ "$mode" == full ]];then m=full3;fi
   T="$d/build/$m-$f"; [[ ! -e "$T" ]] || { echo "Probe exists: $T";exit 1; }
   mkdir -p "$T/build/bios"; h=camera; args=(orbit)
   [[ "$mode" == full ]] && { h=full;args=(); }
   (cd "$T";stdbuf -o0 "$O/$h-harness" "$CORE" "$d/build/malice-calibration.$f" "$off" "${args[@]}" >trace.log 2>&1)
  done
 done
done
python "$P/tests/check_idle_flyer_v192.py" "$B" "$P" "$O/omit-old" "$O/omit-new"

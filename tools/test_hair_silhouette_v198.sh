#!/usr/bin/env bash
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O"
SDK="$(realpath "$P/.toolchain/sdk/PSn00bSDK-0.24-Linux")"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
gcc -O2 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/harness"
for d in old new omit;do
 D="$O/$d";mkdir "$D"; [[ "$d" == old ]] && S="$B" || S="$P"
 cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D"
 ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain"
 if [[ "$d" == omit ]];then
 python - "$D/src/day_alice_model.h" <<'PY2'
from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text();i=s.index('static void day_a_tail(');j=s.index('static Pos day_bat_point',i)
s=s[:i]+s[j:];t=' for(int side=-1;side<=1;side+=2)day_a_tail(side,bob,hair*side/2,lean);';assert s.count(t)==1
p.write_text(s.replace(t,' /* diagnostic omit only the two tails */'))
PY2
 fi
 (cd "$D"; make -j1 disc)
 off=$("$SDK/bin/mipsel-none-elf-nm" "$D/build/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
 for f in exe cue;do
  for mode in full humanexact humanwalk;do
   if [[ "$d" == omit && "$mode" == full ]];then continue;fi
   T="$D/build/$mode-$f";mkdir -p "$T/build/bios";args=()
   [[ "$mode" == humanexact ]] && args=(humanphaseexact)
   [[ "$mode" == humanwalk ]] && args=(humanwalk)
   (cd "$T";stdbuf -o0 "$O/harness" "$CORE" "$D/build/malice-calibration.$f" "$off" "${args[@]}" >trace.log 2>&1)
  done
 done
done
python "$P/tests/check_hair_silhouette_v198.py" "$O/old" "$O/new" "$O/omit"

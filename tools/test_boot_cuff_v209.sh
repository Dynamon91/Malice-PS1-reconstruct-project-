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
 python - "$D/src/day_alice_model.h" <<'PY2'
from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text();i=s.index('static void day_a_shoe');j=s.index('/* C730 and user-10/11: small pale angular hand',i);s=s[:i]+s[j:];t='  day_a_shoe(ankle,side);';assert s.count(t)==1;p.write_text(s.replace(t,'  /* shoe omitted for diagnostic */'))
PY2
 fi
 if [[ "$d" == diag ]];then
  (cd "$D"; patch -p1 -i "$P/tests/pillar_contact_after_v203.patch")
  gcc -O0 -I"$D/.toolchain" "$D/tests/psx_harness.c" -ldl -o "$O/pillarharness"
  (cd "$D"; patch -p1 -i "$P/tests/pillar_contact_near_angle_v203.patch")
  gcc -O0 -I"$D/.toolchain" "$D/tests/psx_harness.c" -ldl -o "$O/pillarnearharness"
 fi
 (cd "$D";make -j1 disc)
 off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 param=$("$SDK/bin/mipsel-none-elf-nm" -S "$D/build/malice-calibration.elf"|python -c 'import sys;d={};[(d.update({a[3]:(int(a[0],16)&0xffffffff,int(a[1],16))})) for l in sys.stdin if len(a:=l.split())==4 and a[3] in ("db","next","active")];print("%x,%x,%x,%x,%d"%(d["db"][0],d["next"][0],d["active"][0],d["db"][1],112*1024))')
 for f in exe cue;do
  if [[ "$d" == diag ]];then
   for mode in moonpillarallfast moonpillarallnearangle;do
    T="$D/build/$mode-$f";mkdir -p "$T/build/bios";h="$O/pillarharness";[[ "$mode" == moonpillarallnearangle ]]&&h="$O/pillarnearharness"
    (cd "$T";stdbuf -o0 "$h" "$CORE" "$D/build/malice-calibration.$f" "$off" moonpillarallfast >trace.log 2>&1)
   done
   continue
  fi
  for mode in full humanphaseexact humanwalk escortpacket2 sandplant firecorridor moonhazard-pace moonhazardclose-pace;do
   [[ "$d" == omit && "$mode" != humanphaseexact && "$mode" != humanwalk ]] && continue
   T="$D/build/$mode-$f";mkdir -p "$T/build/bios";args=()
   case "$mode" in full) ;; escortpacket2)args=(escortpacket "$param");; *-pace)args=("${mode%-pace}");; *)args=("$mode");;esac
   (cd "$T";stdbuf -o0 "$O/harness" "$CORE" "$D/build/malice-calibration.$f" "$off" "${args[@]}" >trace.log 2>&1)
  done
 done
done
python "$P/tests/check_boot_cuff_v209.py" "$O/old" "$O/new" "$O/omit" "$O/diag"

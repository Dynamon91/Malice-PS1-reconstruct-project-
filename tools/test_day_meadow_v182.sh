#!/usr/bin/env bash
# Actual native local green-light verification; clean v181/v182 checkouts.
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O/neutral"
N="$O/neutral";cp -a "$P"/{src,tests,tools,Makefile,disc.xml} "$N/"
ln -s "$(realpath "$P/.toolchain")" "$N/.toolchain"
python - "$N" <<'PY'
from pathlib import Path
import re,sys
p=Path(sys.argv[1])/'src/day_scene.h';s=p.read_text()
rows=[tuple(map(int,m)) for m in re.findall(r'\{(-?\d+),(-?\d+),(-?\d+)\}',s.split('day_rows[][3]={')[1].split('};')[0])]
def trig(a,cos=True):
 w=((a-(0 if cos else 1024)+1024)&2047)-1024;v=w*w>>6;q=((19900-((879*v)>>12))*v)>>16
 return q-4096 if ((a+(1024 if cos else 0))&2048) else 4096-q
def clamp(v,a,b):return max(a,min(b,v))
def light(x,z):
 dx=x+490;dz=z-570;shade=clamp(660-abs(dx)-abs(dz),0,600)*41//600
 return clamp(120-shade+(12*trig(x*3+z,False)>>12)+(9*trig(z*5-x)>>12),72,145)
table=[];bank=[]
for z,l,rr in rows[:7]:
 colors=[light(l+90+(rr-l-225)*j//5,z) for j in range(6)]
 table.append(' {'+','.join(f'0x{v:02x}{v:02x}{v:02x}' for v in colors)+'}')
 bank.append(' {'+','.join(f'0x{v:02x}{v:02x}{v:02x}'for v in [colors[0]*3//4,colors[-1]*3//4])+'}')
for name,v in [('day_meadow_light',table),('day_meadow_bank',bank)]:
 s=re.sub(r'(static const uint32_t '+name+r'\[7\]\[\d+\]=\{\n).*?(\n\};)',lambda m:m[1]+',\n'.join(v)+m[2],s,flags=re.S)
p.write_text(s)
PY
SDK="$(realpath "$P/.toolchain/sdk/PSn00bSDK-0.24-Linux")"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
cmp "$B/tests/psx_harness.c" "$P/tests/psx_harness.c"
cmp "$B/tests/day_root_harness.c" "$P/tests/day_root_harness.c"
gcc -O0 -I"$P/.toolchain" "$P/tests/day_root_harness.c" -ldl -o "$O/root-harness"
gcc -O2 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/full-harness"
for d in "$B" "$P" "$N";do
 (cd "$d"; make -j2 disc)
 off=$("$SDK/bin/mipsel-none-elf-nm" "$d/build/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
 for f in exe cue;do
  modes=(camera);if [[ "$d" != "$N" ]];then modes+=(full dayroot);fi
  for mode in "${modes[@]}";do
   T="$d/build/$mode-$f";[[ ! -e "$T" ]] || { echo "Probe exists: $T";exit 1; }
   mkdir -p "$T/build/bios"
   if [[ "$mode" == dayroot ]];then
    (cd "$T";stdbuf -o0 "$O/root-harness" "$CORE" "$d/build/malice-calibration.$f" "$off" >trace.log 2>&1;cp build/root-*.ppm .)
   elif [[ "$mode" == camera ]];then
    (cd "$T";stdbuf -o0 "$O/full-harness" "$CORE" "$d/build/malice-calibration.$f" "$off" camera >trace.log 2>&1;cp build/day-*.ppm .)
   else
    (cd "$T";stdbuf -o0 "$O/full-harness" "$CORE" "$d/build/malice-calibration.$f" "$off" >trace.log 2>&1)
    cp "$T/trace.log" "$d/build/test-$f.log";if [[ "$f" == cue ]];then cp "$T/build/"*.ppm "$d/build/";fi
   fi
  done
 done
done
python "$P/tests/check_day_meadow_v182.py" "$B" "$P" "$N"

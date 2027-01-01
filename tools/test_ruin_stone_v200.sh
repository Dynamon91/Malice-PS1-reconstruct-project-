#!/usr/bin/env bash
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O"
SDK="$(realpath "$P/.toolchain/sdk/PSn00bSDK-0.24-Linux")"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/harness"
for d in old new marker;do
 D="$O/$d";mkdir "$D"; [[ "$d" == old ]] && S="$B" || S="$P"
 cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D"
 ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain"
 if [[ "$d" == marker ]];then
 python - "$D/src" <<'PY2'
from pathlib import Path
import re,sys
d=Path(sys.argv[1]);p=d/'moon_platform_textures.h';s=p.read_text();m=re.search(r'(static const uint16_t moon_platform_tex\[8192\][^{]*\{)(.*?)(\};)',s,re.S);u=[int(x,16)for x in re.findall(r'0x[0-9a-fA-F]+',m.group(2))];v=[0x7c1f if i%128>=64 else x for i,x in enumerate(u)];p.write_text(s[:m.start()]+m.group(1)+'\n'+''.join(' '+','.join(f'0x{x:04x}'for x in v[i:i+16])+',\n'for i in range(0,len(v),16))+m.group(3)+s[m.end():])
p=d/'moon_scene.h';s=p.read_text();i=s.index('static void moon_ruin_platform');j=s.index('static void moon_ruin_pillar',i);t=s[i:j].replace('0x171b10','0xd020d0');s=s[:i]+t+s[j:];s=s.replace('0x162b22);box(245,-94,2084,160,12,10,0x162b22)','0xd020d0);box(245,-94,2084,160,12,10,0xd020d0)');p.write_text(s)
PY2
 fi
 (cd "$D"; make -j1 disc)
 off=$("$SDK/bin/mipsel-none-elf-nm" "$D/build/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
 for f in exe cue;do
  for mode in full moonruin2;do
   m="$mode"; [[ "$d" == new && "$mode" == full && "$f" == cue ]] && m=full2
   T="$D/build/$m-$f";mkdir -p "$T/build/bios";args=()
   [[ "$mode" == moonruin2 ]] && args=(moonruin)
   (cd "$T";stdbuf -o0 "$O/harness" "$CORE" "$D/build/malice-calibration.$f" "$off" "${args[@]}" >trace.log 2>&1)
  done
 done
done
python "$P/tests/check_ruin_stone_v200.py" "$O/old" "$O/new" "$O/marker"

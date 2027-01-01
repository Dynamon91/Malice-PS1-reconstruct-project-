#!/usr/bin/env bash
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O"
SDK="$(realpath "$P/.toolchain/sdk/PSn00bSDK-0.24-Linux")"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
gcc -O2 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/harness"
for d in old new marker;do
 D="$O/$d";mkdir "$D"; [[ "$d" == new ]] && S="$P" || S="$B"
 cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D"
 ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain"
 if [[ "$d" == marker ]];then
 python - "$D/src/day_alice_textures.h" "$P/src/day_alice_textures.h" <<'PY2'
from pathlib import Path
import re,sys
p=Path(sys.argv[1]);s=p.read_text();q=Path(sys.argv[2]).read_text()
extra={543,546,608,672,734,737,801,863,992,1054,1118}
for n in ('day_alice_face','day_alice_blink'):
 pat=fr'(static const uint16_t {n}\[4096\][^{{]*{{)(.*?)(\}};)'
 m=re.search(pat,s,re.S);u=[int(x,16)for x in re.findall(r'0x[0-9a-fA-F]+',m.group(2))];v=[int(x,16)for x in re.findall(r'0x[0-9a-fA-F]+',re.search(pat,q,re.S).group(2))]
 w=[0x7c1f if a!=b or i in extra else a for i,(a,b)in enumerate(zip(u,v))]
 s=s[:m.start()]+m.group(1)+'\n'+''.join(' '+','.join(f'0x{x:04x}'for x in w[i:i+16])+',\n'for i in range(0,len(w),16))+m.group(3)+s[m.end():]
p.write_text(s)
PY2
 fi
 (cd "$D"; make -j1 disc)
 off=$("$SDK/bin/mipsel-none-elf-nm" "$D/build/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
 for f in exe cue;do
  for mode in full humanexact humanwalk;do
   T="$D/build/$mode-$f";mkdir -p "$T/build/bios";args=()
   [[ "$mode" == humanexact ]] && args=(humanphaseexact)
   [[ "$mode" == humanwalk ]] && args=(humanwalk)
   (cd "$T";stdbuf -o0 "$O/harness" "$CORE" "$D/build/malice-calibration.$f" "$off" "${args[@]}" >trace.log 2>&1)
  done
 done
done
python "$P/tests/check_fringe_v199.py" "$O/old" "$O/new" "$O/marker"

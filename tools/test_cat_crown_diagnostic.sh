#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
P="$PWD"; D=$(realpath -m "$1"); S=$(realpath "$2"); KIND="$3"; shift 3
SDK=$(realpath "${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}")
CORE=$(realpath "${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}")
mkdir -p "$D";cp -a "$S" "$D/src";cp Makefile disc.xml "$D/"
python - "$D/src" "$KIND" <<'PY'
from pathlib import Path
import re,sys
d=Path(sys.argv[1]);p=d/'cat_scene.h';s=p.read_text()
if sys.argv[2]=='old':
 old='cat_head_tri(aw,bw,cw,shade);\n    cat_head_tri(bw,dw,cw,shade);'
 new='unsigned mark=(j==0&&(i==4||i==7))?0xff00ff:shade;\n    cat_head_tri(aw,bw,cw,mark);\n    cat_head_tri(bw,dw,cw,mark);'
 assert s.count(old)==1;s=s.replace(old,new)
 for shade in ('ad2e0d','b32c10','cb370e','97270e','e04414'):
  old=f',0x{shade});';assert s.count(old)==1;s=s.replace(old,',0xff00ff);')
 p.write_text(s)
elif sys.argv[2]=='new':
 old='int saved=texture_tint;texture_tint=rgb;'
 assert s.count(old)==1;p.write_text(s.replace(old,'int saved=texture_tint;texture_tint=0x808080;'))
 (d/'cat_crown_texture.h').write_text('/* Diagnostic only: opaque crown/outer-ear marker. */\nstatic const uint16_t cat_crown_tex_rle[]={0x8800,0x7c1f};\n')
else:raise ValueError(sys.argv[2])
PY
(cd "$D";make SDK="$SDK" -j2 disc)
gcc -O2 -I.toolchain tests/psx_harness.c -ldl -o "$D/psx_crownmarker"
B="$D/build";OFF=$("$SDK/bin/mipsel-none-elf-nm" "$B/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
export D P SDK CORE B OFF
run(){
 mode="$1"; T="$B/$mode-exe";mkdir -p "$T/build/bios"
 (cd "$T";stdbuf -o0 "$D/psx_crownmarker" "$CORE" "$B/malice-calibration.exe" "$OFF" "$mode" >trace.log 2>&1
  cp build/*.ppm .)
 echo "$mode diagnostic PASS"
}
export -f run
printf '%s\n' "$@" | xargs -P 4 -n1 bash -c 'run "$@"' _

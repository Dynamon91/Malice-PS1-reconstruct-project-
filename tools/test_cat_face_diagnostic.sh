#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
P="$PWD"; D=$(realpath -m "$1"); S=$(realpath "$2"); shift 2
SDK=$(realpath "${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}")
CORE=$(realpath "${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}")
mkdir -p "$D";cp -a "$S" "$D/src";cp Makefile disc.xml "$D/"
python - "$D/src" <<'PY'
from pathlib import Path
import re,sys
d=Path(sys.argv[1]);p=d/'cat_textures.h';s=p.read_text()
pat=r'(static const uint16_t cat_face_tex\[4096\] __attribute__\(\(aligned\(4\)\)\)=\{).*?(\};)'
m=re.search(pat,s,re.S);assert m
colors='\n'+'\n'.join(' '+','.join(['0x7c1f']*16)+',' for _ in range(256))+'\n'
p.write_text(s[:m.start()]+m[1]+colors+m[2]+s[m.end():])
PY
(cd "$D";make SDK="$SDK" -j2 disc)
gcc -O2 -I.toolchain tests/psx_harness.c -ldl -o "$D/psx_facemarker"
B="$D/build";OFF=$("$SDK/bin/mipsel-none-elf-nm" "$B/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
export D P SDK CORE B OFF
run(){
 mode="$1"; T="$B/$mode-exe";mkdir -p "$T/build/bios"
 (cd "$T";stdbuf -o0 "$D/psx_facemarker" "$CORE" "$B/malice-calibration.exe" "$OFF" "$mode" >trace.log 2>&1
  cp build/*.ppm .)
 echo "$mode diagnostic PASS"
}
export -f run
printf '%s\n' "$@" | xargs -P 4 -n1 bash -c 'run "$@"' _

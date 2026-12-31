#!/usr/bin/env bash
# Independent native marker build: only tail RGB555 material and cap are replaced.
set -euo pipefail
cd "$(dirname "$0")/.."
P="$PWD"; D=$(realpath -m "${1:-build/tail-marker}")
SDK=$(realpath "${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}")
CORE=$(realpath "${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}")
mkdir -p "$D";cp -a src Makefile disc.xml "$D/"
python - "$D/src" <<'PY'
from pathlib import Path
import sys
d=Path(sys.argv[1]);p=d/'cat_scene.h';s=p.read_text()
old='{0xc94010,0xe5d6e1,0xdac6d5,0xa8320c,0x97270b,0xc13e10,0xe14a13,0xc83a0e}'
assert s.count(old)==1
p.write_text(s.replace(old,'{'+','.join(['0xff00ff']*8)+'}'))
(d/'cat_tail_texture.h').write_text('/* Diagnostic only: opaque magenta tail marker. */\nstatic const uint16_t cat_tail_tex_rle[]={0x9000,0x7c1f};\n')
PY
(cd "$D";make SDK="$SDK" -j2 disc)
gcc -O2 -I.toolchain tests/psx_harness.c -ldl -o "$D/psx_tailmarker"
B="$D/build";OFF=$("$SDK/bin/mipsel-none-elf-nm" "$B/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
export D P SDK CORE B OFF
run(){
 mode="$1"; T="$B/$mode-exe";mkdir -p "$T/build/bios"
 (cd "$T";stdbuf -o0 "$D/psx_tailmarker" "$CORE" "$B/malice-calibration.exe" "$OFF" "$mode" >trace.log 2>&1
  cp build/*.ppm .)
 echo "$mode diagnostic PASS"
}
export -f run
printf '%s\n' catmodel catframe pondjump pondjump-side pondgems pondcross pondwalkoff pondcap menuatlas | xargs -P 4 -n1 bash -c 'run "$@"' _

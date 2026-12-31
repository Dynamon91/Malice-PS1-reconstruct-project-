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
d=Path(sys.argv[1]);p=d/'cat_scene.h';s=p.read_text()
old='if(side>0)cat_head_tri(a,b,c,rgb);else cat_head_tri(a,c,b,rgb);'
assert s.count(old)==1;p.write_text(s.replace(old,old.replace('rgb','0xff00ff')))
PY
(cd "$D";make SDK="$SDK" -j2 disc)
gcc -O2 -I.toolchain tests/psx_harness.c -ldl -o "$D/psx_earmarker"
B="$D/build";OFF=$("$SDK/bin/mipsel-none-elf-nm" "$B/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
export D P SDK CORE B OFF
run(){
 mode="$1"; T="$B/$mode-exe";mkdir -p "$T/build/bios"
 (cd "$T";stdbuf -o0 "$D/psx_earmarker" "$CORE" "$B/malice-calibration.exe" "$OFF" "$mode" >trace.log 2>&1
  cp build/*.ppm .)
 echo "$mode diagnostic PASS"
}
export -f run
printf '%s\n' "$@" | xargs -P 4 -n1 bash -c 'run "$@"' _

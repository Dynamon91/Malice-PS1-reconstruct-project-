#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
P="$PWD"; D=$(realpath -m "$1"); S=$(realpath "$2")
SDK=$(realpath "${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}")
mkdir -p "$D"/{src,tools,tests,build/bios};cp -a "$S"/. "$D/src/";cp Makefile disc.xml "$D/"
cp tools/test_escort_bloom.sh "$D/tools/";cp tests/psx_harness.c "$D/tests/";ln -sfn "$P/.toolchain" "$D/.toolchain"
python - "$D/src/escort_scene.h" <<'PY'
from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text()
if 'static void escort_bloom(' in s:
 for base,n in [(-185,1),(-290,2)]:
  f=f'escort_bloom(x,z,{base},h,38+(i&1)*7);';assert s.count(f)==n;s=s.replace(f,'/* diagnostic: suppress pink bulb and stem only */')
else:
 for base,n in [(-185,1),(-290,2)]:
  f=f'box(x,{base},z,7,{base}-h-24,7,0xb65a6a);escort_pink(x,z,h,38+(i&1)*7);';assert s.count(f)==n;s=s.replace(f,'/* diagnostic: suppress pink bulb and stem only */')
p.write_text(s)
PY
(cd "$D";make SDK="$SDK" -j2 disc;bash tools/test_escort_bloom.sh)

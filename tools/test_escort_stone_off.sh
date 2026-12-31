#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
P="$PWD"; D=$(realpath -m "$1"); S=$(realpath "$2")
SDK=$(realpath "${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}")
mkdir -p "$D"/{src,tools,tests,build/bios};cp -a "$S"/. "$D/src/";cp Makefile disc.xml "$D/"
if [ ! -f "$D/src/escort_stone_texture.h" ]; then sed -i "s@ src/escort_stone_texture.h@@" "$D/Makefile"; fi
cp tools/test_escort_stone.sh "$D/tools/";cp tests/psx_harness.c "$D/tests/";ln -sfn "$P/.toolchain" "$D/.toolchain"
python - "$D/src/escort_scene.h" <<'PY'
from pathlib import Path
import sys,re
p=Path(sys.argv[1]);s=p.read_text()
for pattern in [r'escort_floor\(-260,260,4310,5050,-215,[24],1\);',r'escort_floor\(-240,240,5050,5280,-260,[24],1\);',r'escort_threshold_rib\(-1\);escort_threshold_rib\(1\);']:
 s,n=re.subn(pattern,'/* diagnostic: suppress local threshold stone */',s);assert n==1,pattern
a=s.index(' // Blue carved side walls through opening;');b=s.index('\n texture_shade=128;',a)
s=s[:a]+' /* diagnostic: suppress threshold passage walls only */'+s[b:]
p.write_text(s)
PY
(cd "$D";make SDK="$SDK" -j2 disc;bash tools/test_escort_stone.sh)

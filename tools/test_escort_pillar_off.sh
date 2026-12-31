#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
P="$PWD"; D=$(realpath -m "$1"); S=$(realpath "$2")
SDK=$(realpath "${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}")
mkdir -p "$D"/{src,tools,tests,build/bios};cp -a "$S"/. "$D/src/";cp Makefile disc.xml "$D/"
if [ ! -f "$D/src/escort_pillar_texture.h" ]; then sed -i "s@ src/escort_pillar_texture.h@@" "$D/Makefile"; fi
cp tools/test_escort_pillar.sh "$D/tools/";cp tests/psx_harness.c "$D/tests/";ln -sfn "$P/.toolchain" "$D/.toolchain"
python - "$D/src/escort_scene.h" <<'PY'
from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text();f='static void escort_column(int x,int z,int base,int height,int r){'
assert s.count(f)==1
p.write_text(s.replace(f,f+'\n return; /* diagnostic: suppress only this column draw */'))
PY
(cd "$D";make SDK="$SDK" -j2 disc;bash tools/test_escort_pillar.sh)

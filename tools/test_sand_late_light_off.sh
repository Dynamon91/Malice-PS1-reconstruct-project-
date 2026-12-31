#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
P="$PWD"; D=$(realpath -m "$1"); S=$(realpath "$2")
SDK=$(realpath "${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}")
mkdir -p "$D"/{src,tools,tests,build/bios};cp -a "$S"/. "$D/src/";cp "$(dirname "$S")/Makefile" disc.xml "$D/"
cp tools/test_sand_light.sh "$D/tools/";cp tests/psx_harness.c "$D/tests/";ln -sfn "$P/.toolchain" "$D/.toolchain"
python - "$D/src/sand_scene.h" <<'PY'
from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text();i=s.index(' for(int z=2560',s.index('static void sand_late_world('));j=s.index(' texture_tint=0;texture_shade=128;',i);p.write_text(s[:i]+' /* diagnostic: suppress late sand floor only */\n'+s[j:])
PY
(cd "$D";make SDK="$SDK" -j2 disc;bash tools/test_sand_light.sh)

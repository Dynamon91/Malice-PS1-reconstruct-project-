#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
P="$PWD"; D=$(realpath -m "$1"); S=$(realpath "$2")
SDK=$(realpath "${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}")
mkdir -p "$D"/{src,tools,tests,build/bios};cp -a "$S"/. "$D/src/";cp "$(dirname "$S")/Makefile" disc.xml "$D/"
cp tools/test_sand_rock.sh tools/test_sand_rock_late.sh "$D/tools/";cp tests/psx_harness.c "$D/tests/";ln -sfn "$P/.toolchain" "$D/.toolchain"
python - "$D/src/sand_scene.h" <<'PY'
from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text();f='static void sand_rock(int x,int z,int h,int r){';assert s.count(f)==1
p.write_text(s.replace(f,f+'\n return; /* diagnostic: suppress sand rock draws only */'))
PY
(cd "$D";make SDK="$SDK" -j2 disc;bash tools/test_sand_rock.sh;bash tools/test_sand_rock_late.sh)

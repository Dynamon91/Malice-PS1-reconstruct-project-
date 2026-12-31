#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
P="$PWD"; D=$(realpath -m "$1"); S=$(realpath "$2")
SDK=$(realpath "${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}")
mkdir -p "$D"/{src,tools,tests,build/bios};cp -a "$S"/. "$D/src/";cp "$(dirname "$S")/Makefile" disc.xml "$D/"
cp tools/test_fire_corridor.sh "$D/tools/";cp tests/psx_harness.c "$D/tests/";ln -sfn "$P/.toolchain" "$D/.toolchain"
python - "$D/src/fire_scene.h" <<'PY'
from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text();f='static void fire_litquad(Pos a,Pos b,Pos c,Pos d,int mat,int wall){';assert s.count(f)==1;p.write_text(s.replace(f,f+'\n return; /* diagnostic: suppress lit corridor surfaces only */'))
PY
(cd "$D";make SDK="$SDK" -j2 disc;bash tools/test_fire_corridor.sh)

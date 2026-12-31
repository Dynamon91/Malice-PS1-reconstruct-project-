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
p=Path(sys.argv[1]);s=p.read_text();f='static void fire_growth(int x,int z,int h,int rx,int rz){';assert s.count(f)==1;s=s.replace(f,f+'\n return; /* diagnostic: suppress growth surfaces only */')
f='if(coarse_visible(-200,3200,230))';assert s.count(f)==1;s=s.replace(f,'if(0 /* diagnostic: suppress shared violet wedge */)')
p.write_text(s)
PY
(cd "$D";make SDK="$SDK" -j2 disc;bash tools/test_fire_corridor.sh)

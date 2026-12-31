#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
P="$PWD"; D=$(realpath -m "$1"); S=$(realpath "$2")
SDK=$(realpath "${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}")
mkdir -p "$D"/{src,tools,tests,build/bios};cp -a "$S"/. "$D/src/";cp Makefile disc.xml "$D/"
cp tools/test_escort_violetcap.sh "$D/tools/";cp tests/psx_harness.c "$D/tests/";ln -sfn "$P/.toolchain" "$D/.toolchain"
python - "$D/src/escort_scene.h" <<'PY'
from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text()
fn='escort_final_trunk' if 'static void escort_final_trunk(' in s else 'escort_trunk'
f=fn+'(640,8280,1180,175);'+fn+'(-635,8650,1120,220);'
assert s.count(f)==1
p.write_text(s.replace(f,'/* diagnostic: suppress final two trunks only */',1))
PY
(cd "$D";make SDK="$SDK" -j2 disc;bash tools/test_escort_violetcap.sh)

#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
P="$PWD"; D=$(realpath -m "$1"); S=$(realpath "$2"); KIND="$3"; ACTOR="${4:-npc}"
SDK=$(realpath "${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}")
mkdir -p "$D"/{src,tools,tests,build/bios};cp -a "$S"/. "$D/src/";cp Makefile disc.xml "$D/"
cp tools/test_escort_actor.sh "$D/tools/";cp tests/psx_harness.c "$D/tests/";ln -sfn "$P/.toolchain" "$D/.toolchain"
python - "$D/src/escort_scene.h" "$KIND" "$ACTOR" <<'PY'
from pathlib import Path
import re,sys
p=Path(sys.argv[1]);s=p.read_text();fn=f'escort_{sys.argv[3]}_draw'
if sys.argv[2]=='marker':
 a=s.index(f'static void {fn}(void){{');b=s.index('\nstatic void ',a+1)
 x,n=re.subn(r'0x[0-9a-f]{6}','0xff00ff',s[a:b]);assert n>0
 p.write_text(s[:a]+x+s[b:])
elif sys.argv[2]=='off':
 old=fn+'();';assert s.count(old)==1;p.write_text(s.replace(old,'/* diagnostic: suppress only this draw */'))
else:raise ValueError(sys.argv[2])
PY
(cd "$D";make SDK="$SDK" -j2 disc;bash tools/test_escort_actor.sh)

#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
P="$PWD"; D=$(realpath -m "$1"); S=$(realpath "$2"); KIND="$3"
SDK=$(realpath "${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}")
mkdir -p "$D"/{src,tools,tests,build/bios};cp -a "$S"/. "$D/src/";cp Makefile disc.xml "$D/"
cp tools/test_escort_threshold.sh "$D/tools/";cp tests/psx_harness.c "$D/tests/";ln -sfn "$P/.toolchain" "$D/.toolchain"
python - "$D/src/escort_scene.h" "$KIND" <<'PY'
from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text();k=sys.argv[2]
if k in ('old-off','old-off-noalice'):
 f='escort_column(-275,4440,-65,650,95);escort_column(275,4440,-65,650,95);'
 assert s.count(f)==1;s=s.replace(f,'/* diagnostic: suppress threshold pillars only */')
 if k=='old-off-noalice':
  f='escort_npc_draw();alice_draw();day_health_hud();escort_dialog_draw();'
  assert s.count(f)==1;s=s.replace(f,'escort_npc_draw();/* diagnostic: suppress Alice only */day_health_hud();escort_dialog_draw();')
elif k=='new-off':
 f='escort_threshold_rib(-1);escort_threshold_rib(1);';assert s.count(f)==1;s=s.replace(f,'/* diagnostic: suppress threshold ribs only */')
else:raise ValueError(k)
p.write_text(s)
PY
(cd "$D";make SDK="$SDK" -j2 disc;bash tools/test_escort_threshold.sh)

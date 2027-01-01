#!/usr/bin/env bash
# Reproduce the native before/after/appendage-omitted controller probes.
# Arguments: v167 baseline checkout, v168 checkout, empty output directory.
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output must not already exist"; exit 1; }
mkdir -p "$O"/{baseline-probes,neutral}
N="$O/neutral"
cp -a "$B"/{src,tests,tools,Makefile,disc.xml} "$N/"
ln -s "$(realpath "$B/.toolchain")" "$N/.toolchain"
python - "$N/src/wing_scene.h" <<'PY'
from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text()
i=s.index('static void wing_appendage_draw');j=s.index(' // Small pale binding',i)
p.write_text(s[:i]+'static void wing_appendage_draw(int side,int bob){\n'+s[j:])
PY
for d in "$B" "$P" "$N"; do (cd "$d"; make -j2 disc); done
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
SDK="$(realpath "$P/.toolchain/sdk/PSn00bSDK-0.24-Linux")"
cmp "$B/tests/psx_harness.c" "$P/tests/psx_harness.c"
cmp "$B/tests/wing_late_harness.c" "$P/tests/wing_late_harness.c"
gcc -O2 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/main-harness"
gcc -O0 -I"$P/.toolchain" "$P/tests/wing_late_harness.c" -ldl -o "$O/late-harness"
for d in "$B" "$P" "$N"; do
 root="$d/build"; [[ "$d" != "$B" ]] || root="$O/baseline-probes"
 off=$("$SDK/bin/mipsel-none-elf-nm" "$d/build/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
 for f in exe cue; do
  for mode in wingmodel winglate; do
   H="$O/main-harness"; [[ "$mode" != winglate ]] || H="$O/late-harness"
   T="$root/$mode-$f"
   [[ ! -e "$T" ]] || { echo "Probe exists: $T"; exit 1; }
   mkdir -p "$T/build/bios"
   (cd "$T"; stdbuf -o0 "$H" "$CORE" "$d/build/malice-calibration.$f" "$off" "$mode" >trace.log 2>&1; cp build/"$mode"-*.ppm .)
  done
 done
done
# The full controller suite must already have been run in both checkouts,
# with build/test-{exe,cue}.log and build/full-{exe,cue}/build/*.ppm.
python "$P/tests/check_wing_fold_v168.py" "$B" "$O/baseline-probes" "$P" "$N"

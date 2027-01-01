#!/usr/bin/env bash
# Before/after/actual shell-omitted probes. Use fresh v168 and v169 checkouts
# whose full controller suites have already been run as documented.
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output must not already exist"; exit 1; }
mkdir -p "$O"/{old-neutral,new-neutral}
for v in old new; do
 d="$B";[[ "$v" == old ]] || d="$P"
 n="$O/$v-neutral"
 cp -a "$d"/{src,tests,tools,Makefile,disc.xml} "$n/"
 ln -s "$(realpath "$d/.toolchain")" "$n/.toolchain"
 python - "$n/src/wing_scene.h" <<'PY'
from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text()
i=s.index('/* Project the closed folded shell');j=s.index(' // Small pale binding',i)
p.write_text(s[:i]+'static void wing_appendage_draw(int side,int bob){\n'+s[j:])
PY
done
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
SDK="$(realpath "$P/.toolchain/sdk/PSn00bSDK-0.24-Linux")"
cmp "$B/tests/psx_harness.c" "$P/tests/psx_harness.c"
cmp "$B/tests/wing_late_harness.c" "$P/tests/wing_late_harness.c"
gcc -O2 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/main-harness"
gcc -O0 -I"$P/.toolchain" "$P/tests/wing_late_harness.c" -ldl -o "$O/late-harness"
for d in "$B" "$P" "$O/old-neutral" "$O/new-neutral";do
 (cd "$d"; make -j2 disc)
 off=$("$SDK/bin/mipsel-none-elf-nm" "$d/build/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
 for f in exe cue;do
  for mode in wingmodel winglate;do
   H="$O/main-harness";[[ "$mode" != winglate ]]||H="$O/late-harness"
   T="$d/build/$mode-$f"
   [[ ! -e "$T" ]] || { echo "Probe exists: $T"; exit 1; }
   mkdir -p "$T/build/bios"
   (cd "$T";stdbuf -o0 "$H" "$CORE" "$d/build/malice-calibration.$f" "$off" "$mode" >trace.log 2>&1; cp build/"$mode"-*.ppm .)
  done
 done
done
python "$P/tests/check_wing_fold_material_v169.py" "$B" "$P" "$O/old-neutral" "$O/new-neutral"

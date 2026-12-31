#!/usr/bin/env bash
# Independent native no-raised-air-actor diagnostic. Does not alter release.
set -euo pipefail
cd "$(dirname "$0")/.."
P="$PWD"; D=${1:-build/pondjump-diagnostic}
SDK=$(realpath "${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}")
CORE=$(realpath "${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}")
mkdir -p "$D";cp -a src Makefile disc.xml "$D/"
python - "$D/src/cat_scene.h" <<'PY'
from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text()
old='else forest_shadow();cat_draw();cat_particles();'
assert old in s
p.write_text(s.replace(old,'else forest_shadow();if(grounded||!cat_raised_pond_air)cat_draw();cat_particles();'))
PY
(cd "$D";make SDK="$SDK" -j2 disc)
gcc -O2 -I.toolchain tests/psx_harness.c -ldl -o build/psx_pondjumpdiag
B=$(realpath "$D/build");OFF=$("$SDK/bin/mipsel-none-elf-nm" "$B/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
for mode in pondjump pondjump-side pondgems;do
 T="$B/$mode-exe";mkdir -p "$T/build/bios"
 (cd "$T";stdbuf -o0 "$P/build/psx_pondjumpdiag" "$CORE" "$B/malice-calibration.exe" "$OFF" "$mode" >trace.log 2>&1
  if [ "$mode" = pondgems ];then cp build/pondgems-*.ppm .;else cp build/pondjump-*.ppm .;fi)
done

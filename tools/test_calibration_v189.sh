#!/usr/bin/env bash
# Native calibration tile and debug font restoration.
# Arguments: v188, v189 clean checkouts and fresh probe output directory.
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O"
SDK="$(realpath "$P/.toolchain/sdk/PSn00bSDK-0.24-Linux")"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
gcc -O0 -I"$P/.toolchain" "$P/tests/calibration_floor_harness.c" -ldl -o "$O/route-harness"
gcc -O2 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/full-harness"
for d in "$B" "$P";do
 (cd "$d"; make -j2 disc)
 off=$("$SDK/bin/mipsel-none-elf-nm" "$d/build/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
 for f in exe cue;do
  for mode in grid-route full;do
   T="$d/build/$mode-$f";[[ ! -e "$T" ]] || { echo "Probe exists: $T";exit 1; }
   mkdir -p "$T/build/bios"; [[ "$mode" == grid-route ]] && h=route || h=full
   (cd "$T";stdbuf -o0 "$O/$h-harness" "$CORE" "$d/build/malice-calibration.$f" "$off" >trace.log 2>&1)
  done
 done
done
D="$O/readback";mkdir "$D";cp -a "$P"/{src,tests,tools,Makefile,disc.xml} "$D"
ln -s "$(realpath "$P/.toolchain")" "$D/.toolchain"
python "$P/tools/make_grid_probe_v189.py" "$D"
gcc -O0 -I"$P/.toolchain" "$D/tests/calibration_floor_harness.c" -ldl -o "$O/grid-probe"
(cd "$D";make -j2 disc)
nm="$SDK/bin/mipsel-none-elf-nm";elf="$D/build/malice-calibration.elf"
sym(){ "$nm" "$elf"|awk -v sym="$1" '$3==sym{print $1}'; }
for f in exe cue;do
 T="$D/build/grid-probe-$f";mkdir -p "$T/build/bios"
 (cd "$T";stdbuf -o0 "$O/grid-probe" "$CORE" "$D/build/malice-calibration.$f" "$(sym g_trace)" "$(sym grid_probe)" "$(sym font_probe_count)" "$(sym font_probe)" "$(sym font_cold)" >trace.log 2>&1)
done
python "$P/tests/check_calibration_v189.py" "$B" "$P" "$D"

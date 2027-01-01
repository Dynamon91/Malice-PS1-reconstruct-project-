#!/usr/bin/env bash
# Native day tree actual rendering and controller regression.
# Arguments: baseline v179 checkout, candidate v180 checkout, fresh neutral-output directory.
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O/old-omit" "$O/new-omit"
N="$O/old-omit";M="$O/new-omit"
for pair in "$B:$N" "$P:$M";do
 A="${pair%:*}"; D="${pair#*:}";cp -a "$A"/{src,tests,tools,Makefile,disc.xml} "$D/"
 ln -s "$(realpath "$A/.toolchain")" "$D/.toolchain"
 sed -i 's/day_leaf_border();day_tree();day_mush();/day_leaf_border();day_mush();/' "$D/src/day_scene.h"
done
SDK="$(realpath "$P/.toolchain/sdk/PSn00bSDK-0.24-Linux")"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
cmp "$B/tests/psx_harness.c" "$P/tests/psx_harness.c"
gcc -O2 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/harness"
for d in "$B" "$P" "$N" "$M";do
 (cd "$d"; make -j2 disc)
 off=$("$SDK/bin/mipsel-none-elf-nm" "$d/build/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
 for f in exe cue;do
  T="$d/build/camera-$f"
  [[ ! -e "$T" ]] || { echo "Probe exists: $T";exit 1; }
  mkdir -p "$T/build/bios"
  (cd "$T";stdbuf -o0 "$O/harness" "$CORE" "$d/build/malice-calibration.$f" "$off" camera >trace.log 2>&1; cp build/*.ppm .)
  if [[ "$d" == "$B" || "$d" == "$P" ]];then
   T="$d/build/full-$f"
   [[ ! -e "$T" ]] || { echo "Full probe exists: $T";exit 1; }
   mkdir -p "$T/build/bios"
   (cd "$T";stdbuf -o0 "$O/harness" "$CORE" "$d/build/malice-calibration.$f" "$off" >trace.log 2>&1)
   cp "$T/trace.log" "$d/build/test-$f.log"
   if [[ "$f" == cue ]];then cp "$T/build/"*.ppm "$d/build/";fi
  fi
 done
done
python "$P/tests/check_day_trunk_v180.py" "$B" "$P" "$N" "$M"

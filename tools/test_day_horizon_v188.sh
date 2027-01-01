#!/usr/bin/env bash
# Native panorama and face VRAM restoration (diagnostic is not retail).
# Arguments: v187, v188 clean checkouts and fresh probe output directory.
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O"
SDK="$(realpath "$P/.toolchain/sdk/PSn00bSDK-0.24-Linux")"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
cp "$P/src/day_horizon_texture.h" "$O/expected.h"
(cd "$P";python tools/make_day_horizon.py "$B/src/day_horizon_texture.h")
cmp "$P/src/day_horizon_texture.h" "$O/expected.h"
gcc -O2 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/full-harness"
for d in "$B" "$P";do
 (cd "$d"; make -j2 disc)
 off=$("$SDK/bin/mipsel-none-elf-nm" "$d/build/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
 for f in exe cue;do
  for mode in horizon full;do
   T="$d/build/$mode-$f";[[ ! -e "$T" ]] || { echo "Probe exists: $T";exit 1; }
   mkdir -p "$T/build/bios"
   if [[ "$mode" == horizon ]];then
    (cd "$T";stdbuf -o0 "$O/full-harness" "$CORE" "$d/build/malice-calibration.$f" "$off" horizon >trace.log 2>&1)
   else
    (cd "$T";stdbuf -o0 "$O/full-harness" "$CORE" "$d/build/malice-calibration.$f" "$off" >trace.log 2>&1)
   fi
  done
 done
done
D="$O/readback";mkdir "$D";cp -a "$P"/{src,tests,tools,Makefile,disc.xml} "$D"
ln -s "$(realpath "$P/.toolchain")" "$D/.toolchain"
python "$P/tools/make_face_probe_v188.py" "$D" "$O/face-probe-harness.c"
gcc -O0 -I"$P/.toolchain" "$O/face-probe-harness.c" -ldl -o "$O/face-probe-harness"
(cd "$D";make -j2 disc)
nm="$SDK/bin/mipsel-none-elf-nm";elf="$D/build/malice-calibration.elf"
off=$("$nm" "$elf"|awk '$3=="g_trace"{print $1}')
count=$("$nm" "$elf"|awk '$3=="forest_face_probe_count"{print $1}')
probe=$("$nm" "$elf"|awk '$3=="forest_face_probe"{print $1}')
for f in exe cue;do
 T="$D/build/faceprobe-$f";mkdir -p "$T/build/bios"
 (cd "$T";stdbuf -o0 "$O/face-probe-harness" "$CORE" "$D/build/malice-calibration.$f" "$off" faceprobe "$count" "$probe" >trace.log 2>&1)
done
python "$P/tests/check_day_horizon_v188.py" "$B" "$P" "$D"

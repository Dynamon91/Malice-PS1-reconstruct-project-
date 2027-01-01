#!/usr/bin/env bash
# Native day-root collision and shared geometry reproduction.
# Arguments: v180, v181 clean checkouts and fresh probe output directory.
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O"
SDK="$(realpath "$P/.toolchain/sdk/PSn00bSDK-0.24-Linux")"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
cmp "$B/tests/psx_harness.c" "$P/tests/psx_harness.c"
gcc -O0 -I"$P/.toolchain" "$P/tests/day_root_harness.c" -ldl -o "$O/root-harness"
gcc -O2 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/full-harness"
for d in "$B" "$P";do
 (cd "$d"; make -j2 disc)
 off=$("$SDK/bin/mipsel-none-elf-nm" "$d/build/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
 for f in exe cue;do
  for mode in dayroot full camera;do
   T="$d/build/$mode-$f";[[ ! -e "$T" ]] || { echo "Probe exists: $T";exit 1; }
   mkdir -p "$T/build/bios"
   if [[ "$mode" == dayroot ]];then
    (cd "$T";stdbuf -o0 "$O/root-harness" "$CORE" "$d/build/malice-calibration.$f" "$off" >trace.log 2>&1;cp build/root-*.ppm .)
   elif [[ "$mode" == camera ]];then
    (cd "$T";stdbuf -o0 "$O/full-harness" "$CORE" "$d/build/malice-calibration.$f" "$off" camera >trace.log 2>&1;cp build/day-*.ppm .)
   else
    (cd "$T";stdbuf -o0 "$O/full-harness" "$CORE" "$d/build/malice-calibration.$f" "$off" >trace.log 2>&1)
    cp "$T/trace.log" "$d/build/test-$f.log"
    if [[ "$f" == cue ]];then cp "$T/build/"*.ppm "$d/build/";fi
   fi
  done
 done
done
python "$P/tests/check_day_root_v181.py" "$B" "$P"

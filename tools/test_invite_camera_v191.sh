#!/usr/bin/env bash
# Native controller cap invitation and early ride camera regression.
# Arguments: v190 and v191 clean checkouts and fresh probe output directory.
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O"
SDK="$(realpath "$P/.toolchain/sdk/PSn00bSDK-0.24-Linux")"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
gcc -O2 -I"$P/.toolchain" "$P/tests/day_invite_camera_harness.c" -ldl -o "$O/camera-harness"
gcc -O2 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/full-harness"
for d in "$B" "$P";do (cd "$d"; make -j2 disc);done
for d in "$B" "$P";do
 off=$("$SDK/bin/mipsel-none-elf-nm" "$d/build/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
 for f in exe cue;do
  for mode in invite-camera invite-orbit full;do
   m="$mode"; [[ "$d" == "$P" && "$mode" != invite-orbit ]] && m="${mode}3"
   T="$d/build/$m-$f"; [[ ! -e "$T" ]] || { echo "Probe exists: $T";exit 1; }
   mkdir -p "$T/build/bios"; h=camera; args=()
   [[ "$mode" == full ]] && h=full
   [[ "$mode" == invite-orbit ]] && args=(orbit)
   (cd "$T";stdbuf -o0 "$O/$h-harness" "$CORE" "$d/build/malice-calibration.$f" "$off" "${args[@]}" >trace.log 2>&1)
  done
 done
done
python "$P/tests/check_invite_camera_v191.py" "$B" "$P"

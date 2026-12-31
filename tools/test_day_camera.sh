#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
SDK=${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}
CORE=${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}
test -f .toolchain/libretro.h
test -f "$CORE"
gcc -O2 -I.toolchain tests/psx_harness.c -ldl -o build/psx_camera_harness
OFF=$("$SDK/bin/mipsel-none-elf-nm" build/malice-calibration.elf | awk '$3=="g_trace"{print $1}')
mkdir -p build/camera-exe build/camera-cue
for f in exe cue; do
 stdbuf -o0 build/psx_camera_harness "$(realpath "$CORE")" "$PWD/build/malice-calibration.$f" "$OFF" camera > "build/test-camera-$f.log" 2>&1
 cp build/day-camera-*.ppm "build/camera-$f/"
 grep -E '^CAM|^PASS near-trunk|^PASS near trunk|^PASS departing trunk' "build/test-camera-$f.log"
done

#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
SDK=${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}
CORE=${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}
test -f .toolchain/libretro.h
test -f "$CORE"
gcc -O2 -I.toolchain tests/psx_harness.c -ldl -o build/psx_horizon_harness
OFF=$("$SDK/bin/mipsel-none-elf-nm" build/malice-calibration.elf | awk '$3=="g_trace"{print $1}')
mkdir -p build/horizon-exe build/horizon-cue
for f in exe cue; do
 stdbuf -o0 build/psx_horizon_harness "$(realpath "$CORE")" "$PWD/build/malice-calibration.$f" "$OFF" horizon > "build/test-horizon-$f.log" 2>&1
 cp build/day-fly-pose-*.ppm build/day-horizon-orbit-*.ppm build/day-initial.ppm build/day-gem.ppm build/day-red-cap.ppm build/day-ride-invite.ppm build/day-ride-catch.ppm build/day-ride-flight.ppm build/day-ride-islands.ppm build/day-island-land.ppm "build/horizon-$f/"
 grep -E '^PASS C horizon' "build/test-horizon-$f.log"
done

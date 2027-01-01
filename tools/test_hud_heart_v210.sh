#!/usr/bin/env bash
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")";SDK="$(realpath "$P/.toolchain/sdk/PSn00bSDK-0.24-Linux")"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/harness"
for d in old new diag;do
 D="$O/$d";mkdir "$D"; [[ "$d" == old ]] && S="$B" || S="$P"
 cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D"
 ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain"
 if [[ "$d" == diag ]];then
  (cd "$D";patch -p1 -i "$P/tests/hud_vram_v210.patch")
  gcc -O0 -I"$D/.toolchain" "$D/tests/psx_harness.c" -ldl -o "$O/vramharness"
 fi
 (cd "$D";make -j1 disc)
 off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 for f in exe cue;do
  if [[ "$d" == diag ]];then
   T="$D/build/moonload-vram-$f";mkdir -p "$T/build/bios";addr=$("$SDK/bin/mipsel-none-elf-nm" "$D/build/malice-calibration.elf"|awk '$3=="hudvram"{print $1}')
   (cd "$T";stdbuf -o0 "$O/vramharness" "$CORE" "$D/build/malice-calibration.$f" "$off" moonload "$addr" >trace.log 2>&1);continue
  fi
  for mode in full moonhazard-pace moonhazardclose-pace;do
   T="$D/build/$mode-$f";mkdir -p "$T/build/bios";args=();[[ "$mode" != full ]]&&args=("${mode%-pace}")
   (cd "$T";stdbuf -o0 "$O/harness" "$CORE" "$D/build/malice-calibration.$f" "$off" "${args[@]}" >trace.log 2>&1)
  done
 done
done
python "$P/tests/check_hud_heart_v210.py" "$O/old" "$O/new" "$O/diag"

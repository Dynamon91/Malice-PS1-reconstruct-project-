#!/usr/bin/env bash
# usage: v276 baseline, v277 candidate, v233 QA checkout, new output path
set -euo pipefail
B="$(realpath "$1")";P="$(realpath "$2")";QA="$(realpath "$3")";O="$(realpath -m "$4")";[[ ! -e "$O" ]];mkdir "$O"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for k in base new marker-old marker-new vram;do D="$O/$k";mkdir "$D";S="$P"; [[ "$k" == base || "$k" == marker-old ]]&&S="$B";cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D";ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain";done
for k in old new;do python "$P/tests/make_skull_bank_marker_v277.py" "$O/marker-$k";done
(cd "$O/vram";patch -p1 <"$P/tests/skull_bank_vram-v277.patch")
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_skull_bank_v277.c" -ldl -lm -o "$O/camera"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_skull_bank_v277.c" -ldl -lm -o "$O/vram-test"
gcc -O2 -I"$QA/.toolchain" "$QA/tests/psx_endurance_v233.c" -ldl -o "$O/endurance-test"
for k in base new marker-old marker-new vram;do D="$O/$k";(cd "$D";make -j1 disc);off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 for f in exe cue;do
  [[ "$k" == marker-* && "$f" == cue ]]&&continue
  S="$D/build/malice-calibration.$f"
  run(){ local T="$D/build/$1";shift;mkdir -p "$T/build/bios";(cd "$T";timeout 900 stdbuf -o0 "$1" "$CORE" "$S" "$off" "${@:2}" >trace.log 2>&1);}
  case "$k" in
   base)run "full-v276-$f" "$O/camera";run "bank-v277-$f" "$O/camera" bankwalk;run "endurance-v276-$f" "$O/endurance-test" 0x75bcd15;;
   new)run "full-v277-$f" "$O/camera";run "bank-v277-$f" "$O/camera" bankwalk;run "endurance-v277-$f" "$O/endurance-test" 0x75bcd15;;
   marker-*)run "full-v277-$f" "$O/camera";run "bank-v277-$f" "$O/camera" bankwalk;;
   vram)V=$("$D/.toolchain/sdk/PSn00bSDK-0.24-Linux/bin/mipsel-none-elf-nm" "$D/build/malice-calibration.elf"|awk '$3=="skullbankvram"{print $1}');run "vr-v277-$f" "$O/vram-test" bankwalk "$V";;
  esac
 done
done
python "$P/tests/check_skull_bank_v277.py" "$O/base" "$O/new" "$O/marker-old" "$O/marker-new" "$O/vram"

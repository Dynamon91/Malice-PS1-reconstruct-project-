#!/usr/bin/env bash
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for kind in old new marker diag;do
 D="$O/$kind";mkdir "$D";S="$P";[[ "$kind" == old ]]&&S="$B"
 cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D"
 ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain"
 if [[ "$kind" == marker ]];then (cd "$D";patch -p1 < "$P/tests/cliff_marker_v215.patch");fi
 if [[ "$kind" == diag ]];then (cd "$D";patch -p1 < "$P/tests/cliff_vram_v215.patch");fi
 (cd "$D";make -j1 disc)
 off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 if [[ "$kind" != diag ]];then
  gcc -O0 -I"$D/.toolchain" "$D/tests/psx_harness.c" -ldl -o "$D/full-test"
  cp "$D/tests/psx_harness.c" "$D/tests/psx_harness.original.c"
  (cd "$D";patch -p1 < "$P/tests/cliff_orbit_v215.patch")
  gcc -O0 -I"$D/.toolchain" "$D/tests/psx_harness.c" -ldl -o "$D/orbit-test"
  mv "$D/tests/psx_harness.original.c" "$D/tests/psx_harness.c"
 fi
 if [[ "$kind" != marker ]];then
  (cd "$D";patch -p1 < "$P/tests/cliff_load_v215.patch")
  gcc -O0 -I"$D/.toolchain" "$D/tests/psx_harness.c" -ldl -o "$D/load-test"
 fi
 for f in exe cue;do
  [[ "$kind" == marker && "$f" == cue ]]&&continue
  if [[ "$kind" != diag ]];then
   T="$D/build/full-$f";mkdir -p "$T/build/bios";(cd "$T";stdbuf -o0 "$D/full-test" "$CORE" "$D/build/malice-calibration.$f" "$off" >trace.log 2>&1)
   T="$D/build/cliffpalette-$f";mkdir -p "$T/build/bios";(cd "$T";stdbuf -o0 "$D/orbit-test" "$CORE" "$D/build/malice-calibration.$f" "$off" cliffpalette >trace.log 2>&1)
  fi
  if [[ "$kind" != marker ]];then
   addr=();if [[ "$kind" == diag ]];then addr=("$("$D/.toolchain/sdk/PSn00bSDK-0.24-Linux/bin/mipsel-none-elf-nm" "$D/build/malice-calibration.elf"|awk '/ cliffvram$/{print $1;exit}')");test -n "${addr[0]}";fi
   T="$D/build/cliffload-$f";mkdir -p "$T/build/bios";(cd "$T";stdbuf -o0 "$D/load-test" "$CORE" "$D/build/malice-calibration.$f" "$off" cliffload "${addr[@]}" >trace.log 2>&1)
  fi
 done
done
python "$P/tests/check_cliff_caps_v215.py" "$O/old" "$O/new" "$O/marker" "$O/diag"

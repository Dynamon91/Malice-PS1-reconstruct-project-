#!/usr/bin/env bash
# usage: v271 baseline, v272 candidate, v233 QA checkout, new output path
set -euo pipefail
B="$(realpath "$1")";P="$(realpath "$2")";QA="$(realpath "$3")";O="$(realpath -m "$4")";[[ ! -e "$O" ]];mkdir "$O"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for k in base new marker vram;do D="$O/$k";mkdir "$D";S="$P"; [[ "$k" == base ]]&&S="$B";cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D";ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain";done
python "$P/tests/make_bat_boss_marker_v272.py" "$O/marker"
(cd "$O/vram";patch -p1 <"$P/tests/bat_boss_vram-v272.patch")
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_exit_camera_v270.c" -ldl -lm -o "$O/route"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_escort_bat_v245.c" -ldl -lm -o "$O/combat"
gcc -O0 -I"$P/.toolchain" "$P/tests/psx_bat_boss_vram_v272.c" -ldl -lm -o "$O/vram-test"
gcc -O2 -I"$QA/.toolchain" "$QA/tests/psx_endurance_v233.c" -ldl -o "$O/endurance-test"
for k in base new marker vram;do D="$O/$k";(cd "$D";make -j1 disc);off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 for f in exe cue;do
  [[ "$k" == marker && "$f" == cue ]]&&continue
  S="$D/build/malice-calibration.$f"
  run(){ local T="$D/build/$1";shift;mkdir -p "$T/build/bios";(cd "$T";timeout 900 stdbuf -o0 "$1" "$CORE" "$S" "$off" "${@:2}" >trace.log 2>&1);}
  case "$k" in
   base)run "full-v271-$f" "$O/route";run "baseline-humanexact-v272-$f" "$O/route" humanphaseexact;run "baseline-humanwalk-v272-$f" "$O/route" humanwalk;run "baseline-combat-v272-$f" "$O/combat" escortplayercombat;run "endurance-v271-$f" "$O/endurance-test" 0x75bcd15;;
   new|marker)run "full-v272-$f" "$O/route";run "humanexact-v272-$f" "$O/route" humanphaseexact;run "humanwalk-v272-$f" "$O/route" humanwalk;run "combat-v272-$f" "$O/combat" escortplayercombat;[[ "$k" == marker ]]||run "endurance-v272-$f" "$O/endurance-test" 0x75bcd15;;
   vram)V=$("$D/.toolchain/sdk/PSn00bSDK-0.24-Linux/bin/mipsel-none-elf-nm" "$D/build/malice-calibration.elf"|awk '$3=="birdheadvram"{print $1}');run "vr-v272-$f" "$O/vram-test" birdheadvram "$V";;
  esac
 done
done
python "$P/tests/check_bat_boss_v272.py" "$O/base" "$O/new" "$O/base" "$O/marker" "$O/vram"

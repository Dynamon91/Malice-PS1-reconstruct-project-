#!/usr/bin/env bash
# usage: v260 baseline, v261 candidate, v233 QA checkout, new output path
set -euo pipefail
B="$(realpath "$1")";P="$(realpath "$2")";QA="$(realpath "$3")";O="$(realpath -m "$4")";[[ ! -e "$O" ]];mkdir "$O"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for k in base new marker-old marker-new vram contactdiag;do D="$O/$k";mkdir "$D";S="$P"; [[ "$k" == base || "$k" == marker-old ]]&&S="$B";cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D";ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain";done
for k in old new;do python "$P/tests/make_bird_nest_marker_v261.py" "$O/marker-$k";done
(cd "$O/vram";patch -p1 <"$P/tests/nest_vram-v261.patch");(cd "$O/contactdiag";patch -p1 <"$P/tests/headbody_new-v260.patch")
compile(){ gcc -O0 -I"$P/.toolchain" "$P/tests/$1" -ldl -lm -o "$O/$2"; }
compile psx_bird_contact_v260.c full-test
compile psx_bird_contact_stress_v260.c stress-test
compile psx_bird_contact_body_stress_v260.c body-test
compile psx_birdhead_vram_v259.c vram-test
gcc -O2 -I"$QA/.toolchain" "$QA/tests/psx_endurance_v233.c" -ldl -o "$O/endurance-test"
for k in base new marker-old marker-new vram contactdiag;do D="$O/$k";(cd "$D";make -j1 disc);off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 for f in exe cue;do
  [[ "$k" == marker-* && "$f" == cue ]]&&continue
  S="$D/build/malice-calibration.$f"
  run(){ local T="$D/build/$1";shift;mkdir -p "$T/build/bios";(cd "$T";timeout 900 stdbuf -o0 "$1" "$CORE" "$S" "$off" "${@:2}" >trace.log 2>&1);}
  case "$k" in
   base)run "full-v260-$f" "$O/full-test";run "birdhead-v260-$f" "$O/full-test" birdheadmaterial;run "endurance-v260-$f" "$O/endurance-test" 0x75bcd15;run "contactstress-v260-$f" "$O/stress-test" headcontactstress;;
   new)run "full-v261-$f" "$O/full-test";run "birdhead-v261-$f" "$O/full-test" birdheadmaterial;run "endurance-v261-$f" "$O/endurance-test" 0x75bcd15;run "contactstress-v261-$f" "$O/stress-test" headcontactstress;;
   marker-*)run "full-v261-$f" "$O/full-test";run "birdhead-v261-$f" "$O/full-test" birdheadmaterial;;
   vram)V=$("$D/.toolchain/sdk/PSn00bSDK-0.24-Linux/bin/mipsel-none-elf-nm" "$D/build/malice-calibration.elf"|awk '$3=="birdheadvram"{print $1}');run "vr-v261-$f" "$O/vram-test" birdheadvram "$V";;
   contactdiag)V=$("$D/.toolchain/sdk/PSn00bSDK-0.24-Linux/bin/mipsel-none-elf-nm" "$D/build/malice-calibration.elf"|awk '$3=="headbody"{print $1}');run "contactstress-v261-$f" "$O/body-test" headcontactstress "$V";;
  esac
 done
done
python "$P/tests/check_nest_weave_v261.py" "$O/base" "$O/new" "$O/marker-old" "$O/marker-new" "$O/vram" "$O/contactdiag"

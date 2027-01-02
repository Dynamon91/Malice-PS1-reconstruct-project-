#!/usr/bin/env bash
# usage: v259 baseline, v260 candidate, v233 QA checkout, new output path
set -euo pipefail
B="$(realpath "$1")";P="$(realpath "$2")";QA="$(realpath "$3")";O="$(realpath -m "$4")";[[ ! -e "$O" ]];mkdir "$O"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for k in base new geometry marker-old marker-new body-old body-new;do D="$O/$k";mkdir "$D";S="$P"; [[ "$k" == base || "$k" == marker-old || "$k" == body-old ]]&&S="$B";cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D";ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain";done
# Isolate exactly the final shape on the prior route for pixel locality.
for k in geometry marker-new;do cp "$B/src/day_scene.h" "$O/$k/src/day_scene.h";done
for k in old new;do python "$P/tests/make_bird_profile_marker_v260.py" "$O/marker-$k"; (cd "$O/body-$k";patch -p1 <"$P/tests/headbody_$k-v260.patch");done
compile(){ gcc -O0 -I"$P/.toolchain" "$P/tests/$1" -ldl -lm -o "$O/$2"; }
compile psx_birdhead_orbit_v259.c old-route
compile psx_bird_contact_v260.c new-route
compile psx_bird_contact_stress_v260.c new-stress
compile psx_bird_phasealign_base_v260.c align-base
compile psx_bird_phasealign_new_v260.c align-new
compile psx_birdbody_route_v260b.c body-old-test
compile psx_bird_contact_body_v260.c body-new-test
compile psx_bird_contact_body_stress_v260.c body-stress
gcc -O2 -I"$QA/.toolchain" "$QA/tests/psx_endurance_v233.c" -ldl -o "$O/endurance-test"
for k in base new geometry marker-old marker-new body-old body-new;do D="$O/$k";(cd "$D";make -j1 disc);off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 for f in exe cue;do
  [[ "$k" == marker-* && "$f" == cue ]]&&continue
  S="$D/build/malice-calibration.$f"
  run(){ local T="$D/build/$1";shift;mkdir -p "$T/build/bios";(cd "$T";timeout 900 stdbuf -o0 "$1" "$CORE" "$S" "$off" "${@:2}" >trace.log 2>&1);}
  case "$k" in
   base)run "birdhead-v259-$f" "$O/old-route" birdheadmaterial;run "phasealign-v260-$f" "$O/align-base" phasealign;run "endurance-v259-$f" "$O/endurance-test" 0x75bcd15;;
   new)run "full-v260-$f" "$O/new-route";run "birdhead-v260-$f" "$O/new-route" birdheadmaterial;run "phasealign-v260-$f" "$O/align-new" phasealign;run "contactstress-v260-$f" "$O/new-stress" headcontactstress;run "endurance-v260-$f" "$O/endurance-test" 0x75bcd15;;
   geometry|marker-*)run "birdhead-v260-$f" "$O/old-route" birdheadmaterial;;
   body-old|body-new)V=$("$D/.toolchain/sdk/PSn00bSDK-0.24-Linux/bin/mipsel-none-elf-nm" "$D/build/malice-calibration.elf"|awk '$3=="headbody"{print $1}')
    if [[ "$k" == body-old ]];then run "headbody2-v260-$f" "$O/body-old-test" birdbody "$V";else run "contactbody-v260-$f" "$O/body-new-test" birdbody "$V";run "contactstress-v260-$f" "$O/body-stress" headcontactstress "$V";fi;;
  esac
 done
done
python "$P/tests/check_bird_contact_v260.py" "$O/base" "$O/new" "$O/geometry" "$O/marker-old" "$O/marker-new" "$O/body-old" "$O/body-new"

#!/usr/bin/env bash
# usage: v261 baseline, v262 candidate, v233 QA checkout, new output path
set -euo pipefail
B="$(realpath "$1")";P="$(realpath "$2")";QA="$(realpath "$3")";O="$(realpath -m "$4")";[[ ! -e "$O" ]];mkdir "$O"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for k in base new geometry marker-old marker-new body-old body-new;do D="$O/$k";mkdir "$D";S="$P"; [[ "$k" == base || "$k" == marker-old || "$k" == body-old ]]&&S="$B";cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D";ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain";done
for k in geometry marker-new;do python "$P/tests/make_bird_geometry_only_v262.py" "$B" "$O/$k";done
for k in old new;do python "$P/tests/make_bird_body_marker_v262.py" "$O/marker-$k"; (cd "$O/body-$k";patch -p1 <"$P/tests/bodyvolume_$k-v262.patch");done
compile(){ gcc -O0 -I"$P/.toolchain" "$P/tests/$1" -ldl -lm -o "$O/$2"; }
compile psx_bird_contact_v260.c full-test
compile psx_bird_contact_stress_v260.c stress-test
compile psx_birdbody_volume_v262.c body-test
compile psx_bird_eye_v262.c eye-test
compile psx_riddle_sample_v253.c riddle-test
gcc -O2 -I"$QA/.toolchain" "$QA/tests/psx_endurance_v233.c" -ldl -o "$O/endurance-test"
for k in base new geometry marker-old marker-new body-old body-new;do D="$O/$k";(cd "$D";make -j1 disc);off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 for f in exe cue;do
  [[ "$k" == marker-* && "$f" == cue ]]&&continue
  S="$D/build/malice-calibration.$f"
  run(){ local T="$D/build/$1";shift;mkdir -p "$T/build/bios";(cd "$T";timeout 900 stdbuf -o0 "$1" "$CORE" "$S" "$off" "${@:2}" >trace.log 2>&1);}
  case "$k" in
   base)run "full-v261-$f" "$O/full-test";run "birdhead-v261-$f" "$O/full-test" birdheadmaterial;run "endurance-v261-$f" "$O/endurance-test" 0x75bcd15;run "contactstress-v261-$f" "$O/stress-test" headcontactstress;run "riddlesample-v262-$f" "$O/riddle-test" riddlepose;;
   new)run "full-v262-$f" "$O/full-test";run "birdhead-v262-$f" "$O/full-test" birdheadmaterial;run "birdeye-v262-$f" "$O/eye-test" birdheadmaterial;run "endurance-v262-$f" "$O/endurance-test" 0x75bcd15;run "contactstress-v262-$f" "$O/stress-test" headcontactstress;run "riddlesample-v262-$f" "$O/riddle-test" riddlepose;;
   geometry)run "birdhead-v262-$f" "$O/full-test" birdheadmaterial;run "birdeye-v262-$f" "$O/eye-test" birdheadmaterial;;
   marker-*)run "birdhead-v262-$f" "$O/full-test" birdheadmaterial;;
   body-*)V=$("$D/.toolchain/sdk/PSn00bSDK-0.24-Linux/bin/mipsel-none-elf-nm" "$D/build/malice-calibration.elf"|awk '$3=="headbody"{print $1}');run "bodyvolume-v262-$f" "$O/body-test" headcontactstress "$V";;
  esac
 done
done
python "$P/tests/check_bird_body_v262.py" "$O/base" "$O/new" "$O/geometry" "$O/marker-old" "$O/marker-new" "$O/body-old" "$O/body-new"

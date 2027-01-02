#!/usr/bin/env bash
# usage: v265 baseline (known original diagnostic), v266 visual baseline, v267 candidate, v233 QA checkout, new output path
set -euo pipefail
A="$(realpath "$1")";B="$(realpath "$2")";P="$(realpath "$3")";QA="$(realpath "$4")";O="$(realpath -m "$5")";[[ ! -e "$O" ]];mkdir "$O"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for k in base new olddiag newdiag;do D="$O/$k";mkdir "$D";S="$P"; [[ "$k" == base ]]&&S="$B"; [[ "$k" == olddiag ]]&&S="$A";cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D";ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain";done
for k in olddiag newdiag;do (cd "$O/$k";patch -p1 <"$P/tests/bodyvolume_new-v265.patch";patch -p1 <"$P/tests/leg_vertex_capture-v267.patch");done
compile(){ gcc -O0 -I"$P/.toolchain" "$P/tests/$1" -ldl -lm -o "$O/$2"; }
compile psx_nest_support_route_v265.c old-route
compile psx_leg_contact_route_v267.c new-route
compile psx_bird_vertex_audit_v266.c old-vertex
compile psx_leg_vertex_audit_v267.c new-vertex
gcc -O2 -I"$QA/.toolchain" "$QA/tests/psx_endurance_v233.c" -ldl -o "$O/endurance-test"
for k in base new olddiag newdiag;do D="$O/$k";(cd "$D";make -j1 disc);off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 for f in exe cue;do
  S="$D/build/malice-calibration.$f"
  run(){ local T="$D/build/$1";shift;mkdir -p "$T/build/bios";(cd "$T";timeout 900 stdbuf -o0 "$1" "$CORE" "$S" "$off" "${@:2}" >trace.log 2>&1);}
  case "$k" in
   base)run "full-v266-$f" "$O/old-route";run "birdhead-v266-$f" "$O/old-route" birdheadmaterial;run "endurance-v266-$f" "$O/endurance-test" 0x75bcd15;;
   new)run "full-v267-$f" "$O/new-route";run "birdhead-v267-$f" "$O/new-route" birdheadmaterial;run "endurance-v267-$f" "$O/endurance-test" 0x75bcd15;;
   *diag)NM="$D/.toolchain/sdk/PSn00bSDK-0.24-Linux/bin/mipsel-none-elf-nm";V=$("$NM" "$D/build/malice-calibration.elf"|awk '$3=="headbody"{print $1}');L=$("$NM" "$D/build/malice-calibration.elf"|awk '$3=="legvertices"{print $1}');Q=$("$NM" "$D/build/malice-calibration.elf"|awk '$3=="day_bird_lower"{print $1}')
    if [[ "$k" == olddiag ]];then run "vertex-v266-$f" "$O/old-vertex" headcontactstress "$V" "$L";else run "vertex-v267-$f" "$O/new-vertex" headcontactstress "$V" "$L" "$Q";fi;;
  esac
 done
done
python "$P/tests/check_leg_contact_v267.py" "$O/base" "$O/new" "$O/newdiag" "$O/olddiag"
for f in exe cue;do python "$P/tests/check_leg_contact_vertices_v267.py" "$O/olddiag/build/vertex-v266-$f/build/legvertices.bin" "$O/newdiag/build/vertex-v267-$f/build/legvertices.bin";done

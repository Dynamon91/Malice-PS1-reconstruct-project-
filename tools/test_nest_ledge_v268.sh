#!/usr/bin/env bash
# usage: v267 baseline, v268 candidate, v233 QA checkout, new output path
set -euo pipefail
B="$(realpath "$1")";P="$(realpath "$2")";QA="$(realpath "$3")";O="$(realpath -m "$4")";[[ ! -e "$O" ]];mkdir "$O"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
for k in base new marker-old marker-new olddiag newdiag;do D="$O/$k";mkdir "$D";S="$P"; [[ "$k" == base || "$k" == marker-old || "$k" == olddiag ]]&&S="$B";cp -a "$S"/{src,tests,tools,Makefile,disc.xml} "$D";ln -s "$(realpath "$S/.toolchain")" "$D/.toolchain";done
for k in olddiag newdiag;do (cd "$O/$k";patch -p1 <"$P/tests/bodyvolume_new-v265.patch";patch -p1 <"$P/tests/leg_vertex_capture-v267.patch");done
for k in old new;do python "$P/tests/make_nest_ledge_marker_v268.py" "$O/marker-$k";done
compile(){ gcc -O0 -I"$P/.toolchain" "$P/tests/$1" -ldl -lm -o "$O/$2"; }
compile psx_leg_contact_route_v267.c route
compile psx_nest_jump_audit_v268.c jump
gcc -O2 -I"$QA/.toolchain" "$QA/tests/psx_endurance_v233.c" -ldl -o "$O/endurance-test"
for k in base new marker-old marker-new olddiag newdiag;do D="$O/$k";(cd "$D";make -j1 disc);off=$(awk '/ g_trace$/{print $1;exit}' "$D/build/calibration.map")
 for f in exe cue;do
  [[ "$k" == marker-* && "$f" == cue ]]&&continue
  S="$D/build/malice-calibration.$f"
  run(){ local T="$D/$1";shift;mkdir -p "$T/build/bios";(cd "$T";timeout 900 stdbuf -o0 "$1" "$CORE" "$S" "$off" "${@:2}" >trace.log 2>&1);}
  case "$k" in
   base)run "build/full-v267-$f" "$O/route";run "build/birdhead-v267-$f" "$O/route" birdheadmaterial;run "build/endurance-v267-$f" "$O/endurance-test" 0x75bcd15;;
   new)run "build/full-v268-$f" "$O/route";run "build/birdhead-v268-$f" "$O/route" birdheadmaterial;run "build/endurance-v268-$f" "$O/endurance-test" 0x75bcd15;;
   marker-*)run "build/full-v268-$f" "$O/route";run "build/birdhead-v268-$f" "$O/route" birdheadmaterial;;
   *diag)NM="$D/.toolchain/sdk/PSn00bSDK-0.24-Linux/bin/mipsel-none-elf-nm";V=$("$NM" "$D/build/malice-calibration.elf"|awk '$3=="headbody"{print $1}');L=$("$NM" "$D/build/malice-calibration.elf"|awk '$3=="legvertices"{print $1}');Q=$("$NM" "$D/build/malice-calibration.elf"|awk '$3=="day_bird_lower"{print $1}');run "vertex-v268-$f" "$O/jump" headcontactstress "$V" "$L" "$Q";;
  esac
 done
done
python "$P/tests/check_nest_ledge_v268.py" "$O/base" "$O/new" "$O/marker-old" "$O/marker-new" "$O/newdiag" "$O/olddiag"
python "$P/tests/check_nest_jump_vertices_v268.py" "$O/newdiag/vertex-v268-exe/build/legvertices.bin" "$O/newdiag/vertex-v268-cue/build/legvertices.bin"

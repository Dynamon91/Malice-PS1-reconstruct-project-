#!/usr/bin/env bash
# Native leading-form and ribbon visual omission and ordinary route checks.
# Baseline and candidate must be separate clean checkouts of v175/v176;
# build with the same SDK and run full-suite harness into build/test-{exe,cue}.log.
# Existing target capture trees are never overwritten.
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O/old-omit" "$O/new-omit" "$O/old-tether" "$O/new-tether"
N="$O/old-omit";M="$O/new-omit";J="$O/old-tether";K="$O/new-tether"
for pair in "$B:$N" "$P:$M" "$B:$J" "$P:$K";do
 A="${pair%:*}"; D="${pair#*:}"; cp -a "$A"/{src,tests,tools,Makefile,disc.xml} "$D/"
 ln -s "$(realpath "$A/.toolchain")" "$D/.toolchain"
done
python - "$B" "$N" "$M" "$J" "$K" "$O" <<'PY2'
from pathlib import Path
import sys
B,N,M,J,K,O=map(Path,sys.argv[1:])
for D in (N,M):
 p=D/'src/wing_scene.h';s=p.read_text()
 a=s.index('static void wing_lead_draw(void){');b=s.index('\n}',a)
 q=s[a:b].replace(' wing_leading_form(x,z);','').replace(' wing_leading_form(x,z,lift,lateral);','').replace(' wing_tether_draw(a,b);','')
 p.write_text(s[:a]+q+s[b:])
for D in (J,K):
 p=D/'src/wing_scene.h';s=p.read_text()
 p.write_text(s.replace(' wing_tether_draw(a,b);',' /* Only tether omitted for visual length proof. */'))
src=(B/'tests/psx_harness.c').read_text()
a=src.index(' if(argc>4&&!strcmp(argv[4],"wingmodel")){');b=src.index('  for(int pg=2;',a)
s=src[:a]+src[a:b].replace('"wingmodel"','"wingcrest"').replace('wingmodel-%s.ppm','wingcrest-%s.ppm').replace('WINGMODEL %s','WINGCREST %s').replace('j<32','j<80')+'  printf("PASS WINGCREST 80 actual idle phases\\n");retro_unload_game();retro_deinit();dlclose(h);return 0;\n  #undef WI_SHOT\n  #undef WI_TAP\n }\n return 1;\n}\n'
(O/'crest-probe.c').write_text(s)
PY2
SDK="$(realpath "$P/.toolchain/sdk/PSn00bSDK-0.24-Linux")"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
cmp "$B/tests/psx_harness.c" "$P/tests/psx_harness.c";cmp "$B/tests/wing_late_harness.c" "$P/tests/wing_late_harness.c"
cmp "$B/tests/wing_edge_harness.c" "$P/tests/wing_edge_harness.c"
gcc -O0 -I"$P/.toolchain" "$O/crest-probe.c" -ldl -o "$O/crest-probe"
gcc -O2 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/main-harness"
gcc -O0 -I"$P/.toolchain" "$P/tests/wing_late_harness.c" -ldl -o "$O/late-harness"
gcc -O0 -I"$P/.toolchain" "$P/tests/wing_edge_harness.c" -ldl -o "$O/edge-harness"
for d in "$B" "$P" "$N" "$M" "$J" "$K";do
 (cd "$d"; make -j2 disc)
 off=$("$SDK/bin/mipsel-none-elf-nm" "$d/build/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
 for f in exe cue;do
  for mode in wingcrest wingmodel winglate;do
   if [[ "$d" == "$J" || "$d" == "$K" ]];then [[ "$mode" == wingcrest ]] || continue;fi
   H="$O/main-harness";[[ "$mode" != winglate ]]||H="$O/late-harness";[[ "$mode" != wingcrest ]]||H="$O/crest-probe"
   T="$d/build/$mode-$f"
   [[ ! -e "$T" ]] || { echo "Probe exists: $T"; exit 1; }
   mkdir -p "$T/build/bios"
   (cd "$T";stdbuf -o0 "$H" "$CORE" "$d/build/malice-calibration.$f" "$off" "$mode" >trace.log 2>&1; cp build/"$mode"-*.ppm .)
  done
  if [[ "$d" == "$B" || "$d" == "$P" ]];then
   for mode in left right jump;do
    T="$d/build/edge-$mode-$f";[[ ! -e "$T" ]]||{ echo "Probe exists: $T";exit 1; }
    mkdir -p "$T/build/bios"
    (cd "$T";stdbuf -o0 "$O/edge-harness" "$CORE" "$d/build/malice-calibration.$f" "$off" "$mode" >trace.log 2>&1)
   done
  fi
 done
done
python "$P/tests/check_wing_leading_v176.py" "$B" "$P" "$N" "$M" "$J" "$K"

#!/usr/bin/env bash
# Native woodland trail visual omission and ordinary route checks.
# Baseline and candidate must be separate clean checkouts of v177/v178;
# build with the same SDK and run full-suite harness into build/test-{exe,cue}.log.
# Existing target capture trees are never overwritten.
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O/old-omit" "$O/new-omit"
N="$O/old-omit";M="$O/new-omit"
for pair in "$B:$N" "$P:$M";do
 A="${pair%:*}"; D="${pair#*:}"; cp -a "$A"/{src,tests,tools,Makefile,disc.xml} "$D/"
 ln -s "$(realpath "$A/.toolchain")" "$D/.toolchain"
done
python - "$B" "$N" "$M" "$O" <<'PY2'
from pathlib import Path
import sys
B,N,M,O=map(Path,sys.argv[1:])
p=N/'src/wing_scene.h';s=p.read_text()
a=s.index('static void wing_floor_draw(void){');b=s.index('static void wing_tree_draw',a)
q=s[a:b].replace('   wing_lit_quad((Pos){x,0,z}', '   if(!wing_tutorial&&player.z<3000&&z>=640&&z<2400&&(i==2||i==3))continue;\n   wing_lit_quad((Pos){x,0,z}',1)
p.write_text(s[:a]+q+s[b:])
p=M/'src/wing_scene.h';s=p.read_text()
a=s.index('static __attribute__((noinline)) void wing_floor_draw_path(void){');b=s.index('static void wing_floor_draw(void){',a)
q=s[a:b];i=q.index('   if(z>=640');j=q.index('   }else',i)
q=q[:i]+'   if(z>=640&&z<2400&&(i==2||i==3))continue;\n'+q[j+len('   }else\n'):]
p.write_text(s[:a]+q+s[b:])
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
for d in "$B" "$P" "$N" "$M";do
 (cd "$d"; make -j2 disc)
 off=$("$SDK/bin/mipsel-none-elf-nm" "$d/build/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
 for f in exe cue;do
  for mode in wingcrest wingmodel winglate;do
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
python "$P/tests/check_wing_trail_v178.py" "$B" "$P" "$N" "$M"

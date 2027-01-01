#!/usr/bin/env bash
# Native target and common visual omission; use clean v171/v172 checkouts.
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output must not already exist"; exit 1; }
mkdir -p "$O/neutral" "$O/stance";N="$O/neutral";S="$O/stance"
cp -a "$B"/{src,tests,tools,Makefile,disc.xml} "$N/"
ln -s "$(realpath "$B/.toolchain")" "$N/.toolchain"
cp -a "$P"/{src,tests,tools,Makefile,disc.xml} "$S/"
ln -s "$(realpath "$P/.toolchain")" "$S/.toolchain"
python - "$B" "$O" <<'PY'
from pathlib import Path
import sys
B,O=map(Path,sys.argv[1:])
q=O/'neutral/src/wing_scene.h';s=q.read_text()
s=s.replace('a_ell(0,-53,0,20,19,17,0x163a86);','').replace('  a_limb((Pos){side*11,-55,0},(Pos){side*20,-15,k},10,7,0x173582);\n','').replace('  a_ell(side*20,-11,k+5,20,11,26,boot);\n','')
q.write_text(s)
q=O/'stance/src/wing_scene.h';s=q.read_text()
a=s.index('// C204 dark forest boots versus C248 gold-lit ground.');b=s.index('wing_rider_head(bob,red);',a);q.write_text(s[:a]+s[b:])
src=(B/'tests/psx_harness.c').read_text()
a=src.index(' if(argc>4&&!strcmp(argv[4],"wingmodel")){');b=src.index('  for(int pg=2;',a)
s=src[:a]+src[a:b].replace('"wingmodel"','"wingcrest"').replace('wingmodel-%s.ppm','wingcrest-%s.ppm').replace('WINGMODEL %s','WINGCREST %s').replace('j<32','j<80')+'  printf("PASS WINGCREST 80 actual idle phases\\n");retro_unload_game();retro_deinit();dlclose(h);return 0;\n  #undef WI_SHOT\n  #undef WI_TAP\n }\n return 1;\n}\n'
(O/'crest-probe.c').write_text(s)
PY
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")";SDK="$(realpath "$P/.toolchain/sdk/PSn00bSDK-0.24-Linux")"
cmp "$B/tests/psx_harness.c" "$P/tests/psx_harness.c";cmp "$B/tests/wing_late_harness.c" "$P/tests/wing_late_harness.c"
gcc -O0 -I"$P/.toolchain" "$O/crest-probe.c" -ldl -o "$O/crest-probe"
gcc -O2 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/main-harness"
gcc -O0 -I"$P/.toolchain" "$P/tests/wing_late_harness.c" -ldl -o "$O/late-harness"
for d in "$B" "$P" "$N" "$S";do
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
 done
done
# Requires the standard full controller-suite logs in both checkouts.
python "$P/tests/check_wing_lower_v172.py" "$B" "$P" "$N" "$S"

#!/usr/bin/env bash
# Reproduce the local crest omission/cache checks using clean v169/v170
# checkouts with standard full-controller suite logs and images already saved.
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output must not already exist"; exit 1; }
mkdir -p "$O"/{baseline-crest,neutral,uncached}
for mode in neutral uncached;do
 d="$P"; [[ "$mode" != neutral ]]||d="$B"
 n="$O/$mode";cp -a "$d"/{src,tests,tools,Makefile,disc.xml} "$n/"
 ln -s "$(realpath "$d/.toolchain")" "$n/.toolchain"
done
python - "$B" "$P" "$O" <<'PY'
from pathlib import Path
import sys
B,P,O=map(Path,sys.argv[1:])
q=O/'neutral/src/wing_scene.h';s=q.read_text()
a=s.index(' // Elevated segmented warm crest, visible above the rear rider in C174.')
b=s.index(' // Small pale angular surface highlights',a);q.write_text(s[:a]+s[b:])
q=O/'uncached/src/wing_scene.h';s=q.read_text()
h=s.index('// Cache the local world-space crest projections')
k=s.index('static void wing_leading_form',h);s=s[:h]+s[k:]
a=s.index(' // C174--198.5 shows a repeating warm stacked form:');b=s.index(' // Small pale angular surface highlights',a)
q.write_text(s[:a]+(P/'tests/wing_crest_uncached.inc').read_text()+s[b:])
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
for d in "$B" "$P" "$O/neutral" "$O/uncached";do
 (cd "$d"; make -j2 disc)
 off=$("$SDK/bin/mipsel-none-elf-nm" "$d/build/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
 for f in exe cue;do
  for mode in wingcrest wingmodel winglate;do
   H="$O/main-harness";[[ "$mode" != winglate ]]||H="$O/late-harness";[[ "$mode" != wingcrest ]]||H="$O/crest-probe"
   T="$d/build/$mode-$f"
   [[ "$d" != "$B" || "$mode" != wingcrest ]]||T="$O/baseline-crest/$mode-$f"
   [[ ! -e "$T" ]] || { echo "Probe exists: $T"; exit 1; }
   mkdir -p "$T/build/bios"
   (cd "$T";stdbuf -o0 "$H" "$CORE" "$d/build/malice-calibration.$f" "$off" "$mode" >trace.log 2>&1; cp build/"$mode"-*.ppm .)
  done
 done
done
python "$P/tests/check_wing_crest_v170.py" "$B" "$O/baseline-crest" "$P" "$O/neutral" "$O/uncached"

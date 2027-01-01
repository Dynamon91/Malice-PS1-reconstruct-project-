#!/bin/bash
# Actual controller replay from the documented forest entry, no RAM injection.
set -euo pipefail
cd "$(dirname "$0")/.."
P="$PWD"; R=$(realpath "${1:-build}"); mode="${2:?pass before or after}"; B="$P/build"
SDK=${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}; CORE=${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}
C=$(realpath "$CORE"); mkdir -p "$B"
python - <<'PY'
from pathlib import Path
s=Path('tests/psx_harness.c').read_text()
needle='printf("PASS C selector 6/1/2 loads partial cat forest\\n");'
assert s.count(needle)==1
addition=r'''
 if(argc>4&&(!strcmp(argv[4],"catboundary-before")||!strcmp(argv[4],"catboundary-after"))){
  int after=!strcmp(argv[4],"catboundary-after"),startx=t->x,startz=t->z;
  unsigned hit=t->collisions;
  assert(startx==0&&startz==-173&&t->yaw==0&&t->y==0);
  unsigned moved=0,blocked=0,skipped=0;
  for(int j=0;j<180;j++){
   int ox=t->x;unsigned oc=t->collisions;
   keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(1);
   assert(t->x<=ox&&(ox-t->x)%11==0&&t->collisions>=oc);
   unsigned m=(ox-t->x)/11,b=t->collisions-oc;
   assert(m+b<=3);moved+=m;blocked+=b;if(!m&&!b)skipped++;
   if(after)assert(t->x>=-1424);
  }
  keys=0;
  printf("CATBOUNDARY walk x %d y %d z %d collision %u moved %u blocked %u idle polls %u\n",t->x,t->y,t->z,t->collisions-hit,moved,blocked,skipped);
  assert(t->z==startz&&t->y==0&&!t->overflow);
  assert(t->x==startx-(int)moved*11&&t->collisions-hit==blocked);
  // One video poll can contain multiple guest updates. Assert the real
  // displacements/collision deltas, not an assumed single update per poll.
  if(after)assert(t->x==-1419&&moved==129&&blocked>=50);
  else assert(t->x<-1536&&blocked==0&&moved>=179);
  shot("build/catboundary-walk.ppm");
  int edge=t->x;hit=t->collisions;int apex=0;
  for(int j=0;j<27;j++){
   keys=(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT)|(j==0?(1u<<RETRO_DEVICE_ID_JOYPAD_B):0);
   TICKS(1);if(t->y<apex){apex=t->y;shot("build/catboundary-jump.ppm");}
  }
  keys=0;TICKS(2);
  printf("CATBOUNDARY jump x %d y %d z %d apex %d collision %u\n",t->x,t->y,t->z,apex,t->collisions-hit);
  assert(t->z==startz&&t->y==0&&apex==-132&&!t->overflow);
  if(after)assert(t->x==edge&&t->collisions-hit>=26&&t->collisions-hit<=29);else assert(t->x<=edge-286&&t->collisions==hit);
  edge=t->x;hit=t->collisions;
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(30);keys=0;TICKS(2);
  assert(t->x>=edge+319&&t->x<=edge+341&&t->y==0&&t->z==startz&&t->collisions==hit);
  printf("CATBOUNDARY retreat x %d y %d z %d\n",t->x,t->y,t->z);shot("build/catboundary-retreat.ppm");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_START;TICKS(2);keys=0;TICKS(3);
  assert(t->x==startx&&t->z==startz&&t->y==0&&t->catmask==0&&!t->overflow);
  puts("PASS CATBOUNDARY walk/jump/retreat/reset");
  retro_unload_game();retro_deinit();dlclose(h);return 0;
 }
'''
Path('build/psx_cat_boundary.c').write_text(s.replace(needle,needle+addition))
PY
gcc -O0 -I.toolchain build/psx_cat_boundary.c -ldl -o build/psx_cat_boundary
OFF=$("$SDK/bin/mipsel-none-elf-nm" "$R/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
for f in exe cue;do T="$B/catboundary-$mode-$f";mkdir -p "$T/build/bios"; (cd "$T";stdbuf -o0 "$B/psx_cat_boundary" "$C" "$R/malice-calibration.$f" "$OFF" "catboundary-$mode" >trace.log 2>&1; cp build/catboundary-*.ppm .);grep -E '^CATBOUNDARY |^PASS CATBOUNDARY' "$T/trace.log";done

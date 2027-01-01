#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
P="$PWD"; R=$(realpath "${1:-build}"); mode="${2:?before or after}"; B="$P/build"
SDK=${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}; CORE=${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}
C=$(realpath "$CORE"); mkdir -p "$B"
python - <<'PY'
from pathlib import Path
s=Path('tests/psx_harness.c').read_text()
needle='shot("build/sand-entry.ppm");printf("PASS C selector 6/1/7 distinct dark sandy area\\n");'
assert s.count(needle)==1
addition=r'''
 if(argc>4&&(!strcmp(argv[4],"sandtrunk-before")||!strcmp(argv[4],"sandtrunk-after"))){
  int after=!strcmp(argv[4],"sandtrunk-after");
  assert(t->x==0&&t->z==0&&t->yaw==0&&t->y==133);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;for(int j=0;j<90&&t->z<600;j++)TICKS(1);keys=0;TICKS(2);
  printf("SANDTRUNK approach x %d y %d z %d\n",t->x,t->y,t->z);
  assert(t->z>=590&&t->z<=620&&t->x==0&&t->y==0);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;for(int j=0;j<70&&t->x>-500;j++)TICKS(1);keys=0;TICKS(2);
  printf("SANDTRUNK side x %d y %d z %d\n",t->x,t->y,t->z);
  assert(t->x>=-520&&t->x<=-490&&t->z>=590&&t->z<=620&&t->y==0);
  int sidex=t->x;
  unsigned hit=t->collisions;
  int travel=(2190-t->z)/10;
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(travel);keys=0;TICKS(2);
  printf("SANDTRUNK walk x %d y %d z %d collision %u\n",t->x,t->y,t->z,t->collisions-hit);
  assert(t->x==sidex&&t->y==0&&!t->overflow);
  if(after)assert(t->z<=1890&&t->z>=1850&&t->collisions-hit>=28);
  else assert(t->z>=2180&&t->z<=2200&&t->collisions==hit);
  shot("build/sandtrunkcollision-walk.ppm");
  int edge=t->z;hit=t->collisions;int apex=0;
  for(int j=0;j<27;j++){
   keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(j==0?(1u<<RETRO_DEVICE_ID_JOYPAD_B):0);
   TICKS(1);if(t->y<apex){apex=t->y;shot("build/sandtrunkcollision-jump.ppm");}
  }
  keys=0;TICKS(2);
  printf("SANDTRUNK jump x %d y %d z %d apex %d collision %u\n",t->x,t->y,t->z,apex,t->collisions-hit);
  assert(t->x==sidex&&t->y==0&&apex<0&&!t->overflow);
  if(after)assert(t->z==edge&&t->collisions-hit>=26);else assert(t->z>=edge+260&&t->collisions==hit);
  edge=t->z;hit=t->collisions;
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(30);keys=0;TICKS(2);
  assert(t->z>=edge-310&&t->z<=edge-290&&t->x==sidex&&t->y==0&&t->collisions==hit);
  printf("SANDTRUNK retreat x %d y %d z %d\n",t->x,t->y,t->z);shot("build/sandtrunkcollision-retreat.ppm");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_START;TICKS(2);keys=0;TICKS(3);
  assert(t->x==0&&t->z==0&&t->y==133&&!t->overflow);
  puts("PASS SANDTRUNK walk/jump/retreat/reset");
  retro_unload_game();retro_deinit();dlclose(h);return 0;
 }
'''
Path('build/psx_sand_trunk_collision.c').write_text(s.replace(needle,needle+addition))
PY
gcc -O0 -I.toolchain build/psx_sand_trunk_collision.c -ldl -o build/psx_sand_trunk_collision
OFF=$("$SDK/bin/mipsel-none-elf-nm" "$R/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
for f in exe cue;do T="$B/sandtrunkcollision-$mode-$f";mkdir -p "$T/build/bios"; (cd "$T";stdbuf -o0 "$B/psx_sand_trunk_collision" "$C" "$R/malice-calibration.$f" "$OFF" "sandtrunk-$mode" >trace.log 2>&1; cp build/sandtrunkcollision-*.ppm .);grep -E '^SANDTRUNK |^PASS SANDTRUNK' "$T/trace.log";done

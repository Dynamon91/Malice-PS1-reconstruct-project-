#!/usr/bin/env bash
# Real controller probe; isolated captures do not overwrite the common suite.
set -euo pipefail
cd "$(dirname "$0")/.."
P="$PWD"; R=$(realpath "${1:-build}"); mode="${2:?pass before or after}"; B="$P/build"
SDK=${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}; CORE=${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}
C=$(realpath "$CORE"); mkdir -p "$B"
python - <<'PYCODE'
from pathlib import Path
s=Path('tests/psx_harness.c').read_text()
needle='printf("PASS C witch revisit missing-ingredients response, quest not invented\\n");'
assert s.count(needle)==1
addition=r'''
 if(argc>4&&(!strcmp(argv[4],"witchside-before")||!strcmp(argv[4],"witchside-after"))){
  int after=!strcmp(argv[4],"witchside-after");
  printf("WITCHSIDE post repeat x %d y %d z %d yaw %d\n",t->x,t->y,t->z,t->yaw);
  assert(t->y==0&&t->yaw==0&&!t->witchpage);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;
  for(int j=0;j<90&&t->x<451;j++)TICKS(1);
  keys=0;TICKS(3);
  assert(t->x>=451&&t->x<=462&&t->y==0&&!t->witchpage);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;
  for(int j=0;j<80&&t->z<6944;j++)TICKS(1);
  keys=0;TICKS(3);
  printf("WITCHSIDE start x %d y %d z %d yaw %d\n",t->x,t->y,t->z,t->yaw);
  assert(t->x>=451&&t->x<=462&&t->y==0&&t->z>=6944&&t->z<=6955&&!t->witchpage);
  int x=t->x,z=t->z;unsigned hit=t->collisions;
  shot("build/witchside-start.ppm");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(40);keys=0;TICKS(3);
  printf("WITCHSIDE walk x %d y %d z %d blocked %u\n",t->x,t->y,t->z,t->collisions-hit);
  assert((after?t->x==407:t->x==275)&&t->z==z&&t->y==0&&t->collisions>hit);
  shot("build/witchside-walk.ppm");
  int edge=t->x,apex=0;hit=t->collisions;
  for(int j=0;j<30;j++){keys=(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT)|(j==0?(1u<<RETRO_DEVICE_ID_JOYPAD_B):0);TICKS(1);if(t->y<apex){apex=t->y;shot("build/witchside-jump.ppm");}}
  keys=0;TICKS(3);
  printf("WITCHSIDE jump x %d y %d z %d apex %d blocked %u\n",t->x,t->y,t->z,apex,t->collisions-hit);
  assert(t->x==edge&&t->z==z&&t->y==0&&apex==-132);
  hit=t->collisions;keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(12);keys=0;TICKS(3);
  printf("WITCHSIDE retreat x %d y %d z %d\n",t->x,t->y,t->z);
  assert(t->x-edge==132&&t->z==z&&t->y==0&&t->collisions==hit);
  shot("build/witchside-retreat.ppm");puts("PASS WITCHSIDE native side approach/blocked jump/retreat");
  retro_unload_game();retro_deinit();dlclose(h);return 0;
 }
'''
Path('build/psx_witchside.c').write_text(s.replace(needle,needle+addition))
PYCODE
gcc -O0 -I.toolchain build/psx_witchside.c -ldl -o build/psx_witchside
O=$("$SDK/bin/mipsel-none-elf-nm" "$R/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
for f in exe cue;do T="$B/witchside-$mode-$f";mkdir -p "$T/build/bios"; (cd "$T";stdbuf -o0 "$B/psx_witchside" "$C" "$R/malice-calibration.$f" "$O" "witchside-$mode" >trace.log 2>&1; cp build/witchside-*.ppm .);grep -E '^WITCHSIDE |^PASS WITCHSIDE' "$T/trace.log";done

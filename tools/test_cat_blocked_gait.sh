#!/usr/bin/env bash
# Real controller probe, no memory writes; read native gait/heading/step counters.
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
 if(argc>7&&(!strcmp(argv[4],"catgait-before")||!strcmp(argv[4],"catgait-after"))){
  int after=!strcmp(argv[4],"catgait-after");
  unsigned mo=strtoul(argv[5],0,16)&0x1fffff,st=strtoul(argv[6],0,16)&0x1fffff,he=strtoul(argv[7],0,16)&0x1fffff;
  uint8_t*ram=retro_get_memory_data(RETRO_MEMORY_SYSTEM_RAM);
  assert(ram&&mo+4<=retro_get_memory_size(RETRO_MEMORY_SYSTEM_RAM)&&st+4<=retro_get_memory_size(RETRO_MEMORY_SYSTEM_RAM)&&he+4<=retro_get_memory_size(RETRO_MEMORY_SYSTEM_RAM));
  assert(t->x==0&&t->z==-173&&t->yaw==0&&t->y==0);
  int32_t motion,steps0,steps1,heading;
  // Approach the supported floor boundary with real key input.
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(180);keys=0;TICKS(2);
  assert(t->x==-1419&&t->y==0&&t->z==-173);
  memcpy(&steps0,ram+st,4);unsigned h=t->collisions;
  shot("build/catgait-touch.ppm");
  unsigned moving=0,idle=0;
  for(int j=0;j<35;j++){
   keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(1);
   memcpy(&motion,ram+mo,4);memcpy(&heading,ram+he,4);
   assert(t->x==-1419&&t->y==0&&t->z==-173&&heading==3072&&!t->overflow);
   if(motion)moving++;else idle++;
   if(j==10||j==22||j==34){char fn[64];snprintf(fn,sizeof fn,"build/catgait-hold-%02d.ppm",j);shot(fn);}
  }
  memcpy(&steps1,ram+st,4);
  printf("CATGAIT blocked x %d y %d z %d collisions %u gait %u idle %u steps %d heading %d\n",t->x,t->y,t->z,t->collisions-h,moving,idle,steps1-steps0,heading);
  assert(t->collisions-h>=34&&t->collisions-h<=36);
  if(after)assert(moving==0&&idle==35&&steps1==steps0);
  else assert(moving>=34&&steps1-steps0==(int)(t->collisions-h));
  // Jump from the same boundary, keeping the directional input.
  h=t->collisions;int apex=0;unsigned airborne=0;
  for(int j=0;j<27;j++){
   keys=(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT)|(j==0?(1u<<RETRO_DEVICE_ID_JOYPAD_B):0);
   TICKS(1);memcpy(&motion,ram+mo,4);
   if(t->y<0){assert(motion);airborne++;}
   if(t->y<apex){apex=t->y;shot("build/catgait-jump.ppm");}
  }
  keys=0;TICKS(2);
  assert(t->x==-1419&&t->y==0&&t->z==-173&&apex==-132);
  printf("CATGAIT jump x %d y %d z %d apex %d collisions %u airborne %u\n",t->x,t->y,t->z,apex,t->collisions-h,airborne);
  keys=0;TICKS(4);memcpy(&motion,ram+mo,4);assert(!motion);
  h=t->collisions;memcpy(&steps0,ram+st,4);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(30);memcpy(&motion,ram+mo,4);assert(motion);
  keys=0;TICKS(3);memcpy(&motion,ram+mo,4);memcpy(&steps1,ram+st,4);memcpy(&heading,ram+he,4);
  printf("CATGAIT retreat x %d y %d z %d steps %d heading %d collisions %u gait %d\n",t->x,t->y,t->z,steps1-steps0,heading,t->collisions-h,motion);
  assert(t->x==-1089&&t->y==0&&t->z==-173&&t->collisions==h&&!motion&&heading==1024&&steps1-steps0==30);
  shot("build/catgait-retreat.ppm");
  keys=0;TICKS(2);memcpy(&motion,ram+mo,4);assert(!motion);
  puts("PASS CATGAIT grounded blocked locomotion, airborne gait and retreat");
  retro_unload_game();retro_deinit();dlclose(h);return 0;
 }
'''
# Shadow emulator handle would be invalid in dlclose: name the counter separately.
addition=addition.replace('unsigned h=t->collisions','unsigned hit=t->collisions').replace('t->collisions-h','t->collisions-hit').replace('  h=t->collisions','  hit=t->collisions').replace('t->collisions==h','t->collisions==hit')
Path('build/psx_cat_blocked_gait.c').write_text(s.replace(needle,needle+addition))
PY
gcc -O0 -I.toolchain build/psx_cat_blocked_gait.c -ldl -o build/psx_cat_blocked_gait
nm="$SDK/bin/mipsel-none-elf-nm"
O=$("$nm" "$R/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
M=$("$nm" "$R/malice-calibration.elf"|awk '$3=="alice_motion"{print $1}')
S=$("$nm" "$R/malice-calibration.elf"|awk '$3=="steps"{print $1}')
H=$("$nm" "$R/malice-calibration.elf"|awk '$3=="alice_heading"{print $1}')
test -n "$O" -a -n "$M" -a -n "$S" -a -n "$H"
for f in exe cue;do T="$B/catgait-$mode-$f";mkdir -p "$T/build/bios"; (cd "$T";stdbuf -o0 "$B/psx_cat_blocked_gait" "$C" "$R/malice-calibration.$f" "$O" "catgait-$mode" "$M" "$S" "$H" >trace.log 2>&1; cp build/catgait-*.ppm .);grep -E '^CATGAIT |^PASS CATGAIT' "$T/trace.log";done

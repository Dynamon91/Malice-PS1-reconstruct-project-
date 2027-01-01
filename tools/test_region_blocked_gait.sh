#!/usr/bin/env bash
# Read-only actual controller probes in four native selector areas.
set -euo pipefail
cd "$(dirname "$0")/.."
P="$PWD"; R=$(realpath "${1:-build}"); mode="${2:?pass before or after}"; B="$P/build"
SDK=${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}; CORE=${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}
C=$(realpath "$CORE"); mkdir -p "$B"
python - <<'PYCODE'
from pathlib import Path
s=Path('tests/psx_harness.c').read_text()
needle=' #define TICKS(n) do {unsigned end=t->frames+(n),budget=(n)*12+30;while(t->frames<end&&budget--)retro_run();assert(t->frames>=end);} while(0)'
assert s.count(needle)==1
addition=r'''
 if(argc>8&&(!strcmp(argv[4],"regiongait")||!strcmp(argv[4],"regionjump"))){
  int area=atoi(argv[5]),after=!strcmp(argv[6],"after");
  unsigned mo=strtoul(argv[7],0,16)&0x1fffff,st=strtoul(argv[8],0,16)&0x1fffff;
  uint8_t*ram=retro_get_memory_data(RETRO_MEMORY_SYSTEM_RAM);
  assert(ram&&mo+4<=retro_get_memory_size(RETRO_MEMORY_SYSTEM_RAM)&&st+4<=retro_get_memory_size(RETRO_MEMORY_SYSTEM_RAM));
  #define RB_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  RB_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  RB_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)RB_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  RB_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);RB_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  RB_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);RB_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  RB_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  RB_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=20;while(t->menuarea!=area&&eb--){RB_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  RB_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==area&&t->menusub==6&&t->menulevel==3);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);
  assert(!t->menustate&&t->dayhp==5);
  unsigned toward,away;int ex,ez,ey=0,unit;
  if(area==5){
   assert(t->scene==3&&t->dayintrotick);
   unsigned budget=5000;while(t->dayintrotick&&budget--)retro_run();assert(budget&&t->daypage==1);
   for(int pg=1;pg<=3;pg++){TICKS(45);RB_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);}
   assert(!t->daypage&&!t->x&&t->z==-170);
   keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(39);keys=0;TICKS(3);
   assert(t->z==259&&t->y==0&&t->yaw==0);
   keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(45);keys=0;TICKS(3);assert(t->x==-495&&t->z==259&&t->y==0);
   toward=1u<<RETRO_DEVICE_ID_JOYPAD_UP;away=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;ex=-495;ez=259;unit=11;
  }else if(area==15){
   assert(t->scene==4&&t->moonphase==1);
   unsigned budget=5000;while(t->moonphase&&budget--)retro_run();assert(budget&&!t->moonphase);
   keys=0;TICKS(3);assert(!t->x&&!t->z&&t->yaw==0);
   toward=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;away=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;ex=190;ez=0;unit=10;
  }else if(area==9){
   assert(t->scene==7&&!t->x&&!t->z&&t->yaw==0);
   toward=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;away=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;ex=330;ez=0;unit=10;
  }else{
   assert(area==13&&t->scene==8&&!t->x&&!t->z&&t->yaw==0);
   toward=1u<<RETRO_DEVICE_ID_JOYPAD_UP;away=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;ex=0;ez=810;unit=10;
  }
  unsigned first=t->collisions;
  keys=toward;
  for(int j=0;j<150&&t->collisions==first;j++)TICKS(1);
  keys=0;TICKS(3);
  printf("REGIONGAIT %d touch x %d y %d z %d yaw %d\n",area,t->x,t->y,t->z,t->yaw);
  assert(t->x==ex&&t->y==ey&&t->z==ez&&t->collisions>first&&t->yaw==0&&!t->overflow);
  int32_t motion,steps0,steps1;memcpy(&motion,ram+mo,4);assert(!motion);
  if(!strcmp(argv[4],"regionjump")){
   int apex=0;unsigned airborne=0,jump0=t->jumps,hits=t->collisions;
   for(int j=0;j<28;j++){
    keys=toward|(j==0?(1u<<RETRO_DEVICE_ID_JOYPAD_B):0);
    TICKS(1);memcpy(&motion,ram+mo,4);
    if(t->y<apex)apex=t->y;
    if(t->y<0&&t->vy!=0){assert(motion);airborne++;}
    printf("REGIONJUMP %d %d frame %u root %d %d %d vy %d collisions %u jumps %u heading %d\n",area,j,t->frames,t->x,t->y,t->z,t->vy,t->collisions-hits,t->jumps-jump0,t->heading);
    if(j==0||j==5||j==11||j==17||j==23||j==27){char fn[64];snprintf(fn,sizeof fn,"build/regionjump-%02d.ppm",j);shot(fn);}
    assert(!t->overflow&&!t->packetdrops);
   }
   keys=0;TICKS(4);memcpy(&motion,ram+mo,4);
   assert(t->jumps==jump0+1&&airborne>0&&apex<0&&!motion);
   printf("REGIONJUMPEND %d root %d %d %d apex %d airborne %u collisions %u\n",area,t->x,t->y,t->z,apex,airborne,t->collisions-hits);
   printf("PASS REGIONJUMP %d actual directional jump\n",area);
   retro_unload_game();retro_deinit();dlclose(h);return 0;
  }
  unsigned h0=t->collisions;memcpy(&steps0,ram+st,4);
  shot("build/regiongait-touch.ppm");
  unsigned moving=0,idle=0;
  for(int j=0;j<35;j++){
   keys=toward;TICKS(1);memcpy(&motion,ram+mo,4);
   assert(t->x==ex&&t->y==ey&&t->z==ez&&!t->overflow);
   if(motion)moving++;else idle++;
   if(j==10||j==22||j==34){char fn[64];snprintf(fn,sizeof fn,"build/regiongait-hold-%02d.ppm",j);shot(fn);}
  }
  keys=0;TICKS(3);memcpy(&steps1,ram+st,4);memcpy(&motion,ram+mo,4);
  printf("REGIONGAIT %d held x %d y %d z %d collisions %u moving %u idle %u steps %d heading %d released %d\n",area,t->x,t->y,t->z,t->collisions-h0,moving,idle,steps1-steps0,t->heading,motion);
  assert(t->collisions-h0==35&&!motion&&t->x==ex&&t->y==ey&&t->z==ez);
  if(after)assert(moving==0&&idle==35&&steps1==steps0);else assert(moving==35&&idle==0&&steps1-steps0==35);
  h0=t->collisions;steps0=steps1;keys=away;TICKS(12);memcpy(&motion,ram+mo,4);assert(motion);
  keys=0;TICKS(3);memcpy(&steps1,ram+st,4);memcpy(&motion,ram+mo,4);
  printf("REGIONGAIT %d retreat x %d y %d z %d steps %d collisions %u heading %d idle %d\n",area,t->x,t->y,t->z,steps1-steps0,t->collisions-h0,t->heading,!motion);
  assert(!motion&&t->collisions==h0&&steps1-steps0==12&&abs(t->x-ex)+abs(t->z-ez)==unit*12);
  shot("build/regiongait-retreat.ppm");printf("PASS REGIONGAIT %d actual blocked locomotion and retreat\n",area);
  retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef RB_TAP
 }
'''
Path('build/psx_regiongait.c').write_text(s.replace(needle,needle+addition))
PYCODE
gcc -O0 -I.toolchain build/psx_regiongait.c -ldl -o build/psx_regiongait
NM="$SDK/bin/mipsel-none-elf-nm"
O=$("$NM" "$R/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
M=$("$NM" "$R/malice-calibration.elf"|awk '$3=="alice_motion"{print $1}')
S=$("$NM" "$R/malice-calibration.elf"|awk '$3=="steps"{print $1}')
for kind in regiongait regionjump;do for area in 5 9 13 15;do for f in exe cue;do T="$B/$kind-$mode-$area-$f";mkdir -p "$T/build/bios"; (cd "$T";stdbuf -o0 "$B/psx_regiongait" "$C" "$R/malice-calibration.$f" "$O" "$kind" "$area" "$mode" "$M" "$S" >trace.log 2>&1; cp build/"$kind"-*.ppm .);grep -E '^REGIONGAIT |^PASS REGIONGAIT|^REGIONJUMPEND |^PASS REGIONJUMP' "$T/trace.log";done;done;done

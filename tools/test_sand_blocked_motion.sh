#!/bin/bash
# Actual controller replay of late grounded obstruction, with guest RAM gait flag.
set -euo pipefail
cd "$(dirname "$0")/.."; P="$PWD"; R=$(realpath "${1:-build}"); mode="${2:?before or after}"; B="$P/build"
SDK=${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}; CORE=${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}
C=$(realpath "$CORE"); mkdir -p "$B"
python - <<'PY'
from pathlib import Path
s=Path('tests/psx_harness.c').read_text();i=s.index('if(argc>4&&!strcmp(argv[4],"sandrocklate"))')
needle='assert(t->z==3460&&t->sandlate);SP_SHOT("clearing");'
j=s.index(needle,i)+len(needle)
addition=r'''
  if(argc>6){
   int after=!strncmp(argv[5],"after-",6),rock=!!strstr(argv[5],"rock");
   unsigned at=strtoul(argv[6],0,16)&0x1fffff;uint8_t*ram=retro_get_memory_data(RETRO_MEMORY_SYSTEM_RAM);
   assert(ram&&at+4<=retro_get_memory_size(RETRO_MEMORY_SYSTEM_RAM));
   int dx=rock?0:1,dz=rock?1:0;unsigned key=1u<<(rock?RETRO_DEVICE_ID_JOYPAD_UP:RETRO_DEVICE_ID_JOYPAD_RIGHT);
   keys=key;unsigned hit=t->collisions;
   for(int k=0;k<80&&t->collisions==hit;k++)TICKS(1);
   keys=0;TICKS(2);
   int x=t->x,z=t->z;assert(t->y==0&&t->collisions>hit&&!t->overflow);
   printf("SANDBLOCK touch x %d y %d z %d feet %u\n",x,t->y,z,t->sandfeet);
   assert(rock?(x==0&&z==3890):(x>=410&&x<=450&&z==3460));
   shot("build/sandblock-touch.ppm");
   unsigned f0=t->sandfeet,c0=t->collisions,moving=0,idle=0;
   for(int k=0;k<35;k++){
    keys=key;TICKS(1);int32_t motion;memcpy(&motion,ram+at,4);
    assert(t->x==x&&t->y==0&&t->z==z);
    if(motion)moving++;else idle++;
    if(k==10||k==22||k==34){char fn[64];snprintf(fn,sizeof fn,"build/sandblock-hold-%02d.ppm",k);shot(fn);}
   }
   keys=0;TICKS(2);
   printf("SANDBLOCK hold x %d y %d z %d collisions %u prints %u moving %u idle %u\n",x,t->y,z,t->collisions-c0,t->sandfeet-f0,moving,idle);
   assert(t->collisions-c0>=34&&t->collisions-c0<=36);
   if(after)assert(t->sandfeet==f0&&moving==0&&idle==35);
   else assert(t->sandfeet-f0>=4&&moving>=34);
   f0=t->sandfeet;c0=t->collisions;
   keys=1u<<(rock?RETRO_DEVICE_ID_JOYPAD_DOWN:RETRO_DEVICE_ID_JOYPAD_LEFT);TICKS(21);keys=0;TICKS(2);
   printf("SANDBLOCK retreat x %d y %d z %d prints %u\n",t->x,t->y,t->z,t->sandfeet-f0);
   assert(t->x==x-dx*210&&t->z==z-dz*210&&t->y==0&&t->collisions==c0&&t->sandfeet-f0==3);
   shot("build/sandblock-retreat.ppm");puts("PASS SANDBLOCK grounded stationary gait and footprint check");
   retro_unload_game();retro_deinit();dlclose(h);return 0;
  }
'''
Path('build/psx_sand_blocked_motion.c').write_text(s[:j]+addition+s[j:])
PY
gcc -O0 -I.toolchain build/psx_sand_blocked_motion.c -ldl -o build/psx_sand_blocked_motion
OFF=$("$SDK/bin/mipsel-none-elf-nm" "$R/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
M=$("$SDK/bin/mipsel-none-elf-nm" "$R/malice-calibration.elf"|awk '$3=="alice_motion"{print $1}');test -n "$M"
for obj in trunk rock;do for f in exe cue;do T="$B/sandblock-$mode-$obj-$f";mkdir -p "$T/build/bios"; (cd "$T";stdbuf -o0 "$B/psx_sand_blocked_motion" "$C" "$R/malice-calibration.$f" "$OFF" sandrocklate "$mode-$obj" "$M" >trace.log 2>&1; cp build/sandblock-*.ppm .);grep -E '^SANDBLOCK |^PASS SANDBLOCK' "$T/trace.log";done;done

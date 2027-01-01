#!/usr/bin/env bash
# Replay the native late meadow route, then orbit stationary player at fixed
# guest phase. Generate an additive diagnostic harness; original is untouched.
set -euo pipefail
cd "$(dirname "$0")/.."
SDK=${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}
CORE=${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}
R=${1:-build};P="$PWD";C=$(realpath "$CORE");B=$(realpath "$R")
mkdir -p build
python - <<'PY'
from pathlib import Path
src=Path('tests/psx_harness.c').read_text()
needle=' printf("PASS C cleared opponent cannot deal more damage or duplicate keys\\n");'
assert src.count(needle)==1
addition=r'''
 if(argc>4&&!strcmp(argv[4],"daylateleaves")){
  assert(t->frames<15000);TICKS(15000-t->frames);
  int ox=t->x,oy=t->y,oz=t->z,oa=t->yaw,oh=t->dayhp,initialzoom=t->zoom;
  for(int zm=0;zm<2;zm++){
   unsigned peak=0;
   for(int k=1;k<=128;k++){
    keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(1);
    if(t->packetbytes>peak)peak=t->packetbytes;
    assert(!t->overflow&&!t->packetdrops);
    printf("DAYLATELEAVES %d %d frame %u root %d %d %d yaw %d zoom %u hp %u keys %u bytes %u drop %u\n",zm,k,t->frames,t->x,t->y,t->z,t->yaw,t->zoom,t->dayhp,t->daykeys,t->packetbytes,t->packetdrops);
    if(k%8==0){char name[80];snprintf(name,sizeof name,"build/daylateleaves-%d-%03d.ppm",zm,k);shot(name);}
   }
   keys=0;TICKS(2);
   assert(t->x==ox&&t->y==oy&&t->z==oz&&t->yaw==oa&&t->dayhp==oh&&t->daykeys==2&&!t->overflow&&!t->packetdrops);
   printf("DAYLATELEAVESPEAK %d bytes %u drop %u\n",zm,peak,t->packetdrops);
   keys=1u<<RETRO_DEVICE_ID_JOYPAD_SELECT;TICKS(1);keys=0;TICKS(2);
  }
  assert(t->zoom==initialzoom);
  printf("PASS DAYLATELEAVES 256 actual orbit updates, state preserved\n");
  retro_unload_game();retro_deinit();dlclose(h);return 0;
 }
'''
Path('build/psx_day_late_leaves.c').write_text(src.replace(needle,needle+addition))
PY
gcc -O2 -I.toolchain build/psx_day_late_leaves.c -ldl -o build/psx_day_late_leaves
OFF=$("$SDK/bin/mipsel-none-elf-nm" "$B/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
for f in exe cue;do
 T="$B/daylateleaves-$f";mkdir -p "$T/build/bios"
 (cd "$T";stdbuf -o0 "$P/build/psx_day_late_leaves" "$C" "$B/malice-calibration.$f" "$OFF" daylateleaves >trace.log 2>&1; cp build/daylateleaves-*.ppm .)
 grep -E '^DAYLATELEAVESPEAK |^PASS DAYLATELEAVES ' "$T/trace.log"
done

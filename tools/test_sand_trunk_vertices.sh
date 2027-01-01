#!/bin/bash
# Test-only native RAM readback of shared trunk vertices. Production guest stays unchanged.
set -euo pipefail
cd "$(dirname "$0")/.."; P="$PWD"; D=$(realpath -m "${1:-build/sand-trunk-vertex-probe}")
test ! -e "$D";mkdir -p "$D";cp -a src tests Makefile disc.xml "$D/";ln -s "$P/.toolchain" "$D/.toolchain";mkdir -p "$D/build"
python - "$D" <<'PY'
from pathlib import Path
import sys
d=Path(sys.argv[1]);p=d/'src/sand_scene.h';s=p.read_text()
needle='static void sand_load(void){'
add='''/* Test-only probe: exact guest 12-bit octant coordinates from shared shape. */
static volatile int sand_trunk_probe[12][8][2];
static void sand_trunk_capture(void){
 int n=0;
 #define CAP(tx,tz,r,h) do{for(int i=0;i<8;i++){int rr=SAND_TRUNK_RR(tx,r,0,i);sand_trunk_probe[n][i][0]=tx+mul(rr,icos(i*512));sand_trunk_probe[n][i][1]=tz+mul(rr,isin(i*512));}n++;}while(0)
 SAND_TRUNKS_LATE(CAP);SAND_TRUNKS_EARLY(CAP);
 #undef CAP
}
'''
assert s.count(needle)==1;s=s.replace(needle,add+needle+'sand_trunk_capture();');p.write_text(s)
p=d/'tests/psx_harness.c';s=p.read_text();q='shot("build/sand-entry.ppm");printf("PASS C selector 6/1/7 distinct dark sandy area\\n");'
assert s.count(q)==1
s=s.replace(q,q+r'''
 if(argc>5&&!strcmp(argv[4],"sandtrunkvertices")){
  unsigned at=strtoul(argv[5],0,16)&0x1fffff;uint8_t*ram=retro_get_memory_data(RETRO_MEMORY_SYSTEM_RAM);
  assert(ram&&at+12*8*8<=retro_get_memory_size(RETRO_MEMORY_SYSTEM_RAM));
  for(int n=0;n<12;n++)for(int k=0;k<8;k++){int32_t v[2];memcpy(v,ram+at+(n*8+k)*8,8);printf("SANDTRUNKVERT %d %d %d %d\n",n,k,v[0],v[1]);}
  puts("PASS SANDTRUNKVERT 96 guest vertices");retro_unload_game();retro_deinit();dlclose(h);return 0;
 }
''')
p.write_text(s)
PY
cd "$D";make -j2 disc >build/compile.log 2>&1
gcc -O0 -I.toolchain tests/psx_harness.c -ldl -o build/psx_sand_trunk_vertices
SDK=${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}; CORE=${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}
OFF=$("$SDK/bin/mipsel-none-elf-nm" build/malice-calibration.elf | awk '$3=="g_trace"{print $1}'); V=$("$SDK/bin/mipsel-none-elf-nm" build/malice-calibration.elf | awk '$3=="sand_trunk_probe"{print $1}')
C=$(realpath "$CORE"); B="$PWD/build";test -n "$V"
for f in exe cue;do T="$B/vertices-$f";mkdir -p "$T/build/bios"; (cd "$T";stdbuf -o0 "$B/psx_sand_trunk_vertices" "$C" "$B/malice-calibration.$f" "$OFF" sandtrunkvertices "$V" >trace.log 2>&1;grep -E '^PASS SANDTRUNKVERT ' trace.log);done

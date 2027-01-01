#!/usr/bin/env bash
# Independent diagnostic guest: compare every actual GPU readback word.
set -euo pipefail
cd "$(dirname "$0")/.."
P="$PWD"; D=$(realpath -m "${1:-build/cat-ground-diagnostic}")
SDK=$(realpath "${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}")
CORE=$(realpath "${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}")
mkdir -p "$D/tools";cp -a src Makefile disc.xml "$D/"
if [ -f tools/build_disc_reproducible.py ];then cp -a tools/build_disc_reproducible.py "$D/tools/";fi
python - "$D/src/cat_scene.h" "$D/psx_cat_ground_vram.c" <<'PY'
from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text();i=s.index('static void cat_load_ground(void){')
if 'INDEXED_TEXTURE(cat_ground2_tex)' in s:
 decl='IndexedTexture it=page?(IndexedTexture)INDEXED_TEXTURE(cat_ground2_tex):(IndexedTexture)INDEXED_TEXTURE(cat_ground_tex);'
 expr='it.palette[it.indices[(size_t)y*width+j]]'
 mark='dialog_upload_indexed_strips(&s,(IndexedTexture)INDEXED_TEXTURE(cat_ground2_tex));'
else:
 decl='const uint16_t *raw=page?cat_ground2_tex:cat_ground_tex;'
 expr='raw[(size_t)y*width+j]'
 mark='LoadImage(&s,(const uint32_t*)cat_ground2_tex);DrawSync(0);'
helper='''/* Diagnostic build only: actual GPU readback before dependent uploads. */
static volatile uint32_t cat_ground_vram_hash,cat_ground_vram_count,cat_ground_vram_bad;
static void cat_ground_verify_vram(void){
 uint32_t h=2166136261u,bad=0;
 for(unsigned page=0;page<2;page++){
  unsigned width=page?128:256,rows=(sizeof dialog_pixels/sizeof dialog_pixels[0])/width;
  '''+decl+'''
  for(unsigned y=0;y<256;){
   unsigned n=256-y;if(n>rows)n=rows;
   RECT r={page?896:640,256+y,width,n};DrawSync(0);StoreImage(&r,(uint32_t*)dialog_pixels);DrawSync(0);
   for(unsigned j=0;j<width*n;j++){
    uint16_t w=dialog_pixels[j],want='''+expr+''';if(w!=want)bad++;
    h=(h^(w&255u))*16777619u;h=(h^(w>>8))*16777619u;
   }
   y+=n;
  }
 }
 cat_ground_vram_hash=h;cat_ground_vram_bad=bad;cat_ground_vram_count++;
}
'''
assert s.count(mark)==1;s=s[:i]+helper+s[i:];s=s.replace(mark,mark+'cat_ground_verify_vram();');p.write_text(s)
s=Path('tests/psx_harness.c').read_text()
needle='  MATLAS_TRANS("selector-cat",1u<<RETRO_DEVICE_ID_JOYPAD_B,!t->menustate&&t->scene==2);TICKS(4);shot("build/matlas-cat.ppm");'
old='printf("MATLAS VRAM %s %08x count %u\\n",tag,vh,vc);'
new='unsigned badaddr=strtoul(argv[7],0,16)&0x1fffff;assert(badaddr+4<=retro_get_memory_size(RETRO_MEMORY_SYSTEM_RAM));uint32_t bad;memcpy(&bad,ram+badaddr,4);printf("MATLAS VRAM %s %08x count %u bad %u\\n",tag,vh,vc,bad);'
assert s.count(needle)==s.count(old)==1
s=s.replace(old,new).replace(needle,needle+'MATLAS_VRAM("cat-loaded");')
needle='  MATLAS_TITLE("cat-title");'
assert s.count(needle)==1
s=s.replace(needle,needle+'''
  MATLAS_TRANS("title-selector-cat-repeat",1u<<RETRO_DEVICE_ID_JOYPAD_B,t->menustate==2);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==2);
  MATLAS_TRANS("selector-cat-repeat",1u<<RETRO_DEVICE_ID_JOYPAD_B,!t->menustate&&t->scene==2);TICKS(4);MATLAS_VRAM("cat-reloaded");
  MATLAS_TRANS("cat-title-repeat",(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT)|(1u<<RETRO_DEVICE_ID_JOYPAD_START),t->menustate==1);
  MATLAS_TITLE("cat-title-repeat");
''')
Path(sys.argv[2]).write_text(s)
PY
(cd "$D";make SDK="$SDK" -j2 disc)
gcc -O0 -I.toolchain "$D/psx_cat_ground_vram.c" -ldl -o "$D/psx_cat_ground_vram"
NM="$SDK/bin/mipsel-none-elf-nm"; ELF="$D/build/malice-calibration.elf"
sym(){ "$NM" "$ELF" | awk -v sym="$1" '$3==sym{print $1}'; }
OFF=$(sym g_trace);HASH=$(sym cat_ground_vram_hash);COUNT=$(sym cat_ground_vram_count);BAD=$(sym cat_ground_vram_bad)
test -n "$OFF" && test -n "$HASH" && test -n "$COUNT" && test -n "$BAD"
for f in exe cue;do
 T="$D/build/catvram-$f";mkdir -p "$T/build/bios"
 (cd "$T";stdbuf -o0 "$D/psx_cat_ground_vram" "$CORE" "$D/build/malice-calibration.$f" "$OFF" menuatlas "$HASH" "$COUNT" "$BAD" >trace.log 2>&1; cp build/matlas-*.ppm .)
 grep '^MATLAS VRAM' "$T/trace.log"
done

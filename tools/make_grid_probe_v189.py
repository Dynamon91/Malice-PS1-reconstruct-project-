"""Instrument a disposable native checkout for actual GPU readback."""
from pathlib import Path
import sys
d=Path(sys.argv[1])
p=d/'src/calibration.c';s=p.read_text()
a=s.index('static unsigned calibration_tile_dirty;');b=a+len('static unsigned calibration_tile_dirty;')
s=s[:b]+'''
/* Diagnostic build only, actual GPU readback of shared slots. */
static uint16_t grid_probe_pixels[2048] __attribute__((aligned(4)));
static volatile uint32_t grid_probe[3];
static volatile uint32_t font_probe[8][4],font_probe_count,font_cold[2];
static unsigned grid_probe_diff(void){
 RECT r={640,0,64,32};DrawSync(0);StoreImage(&r,(uint32_t*)grid_probe_pixels);DrawSync(0);
 unsigned n=0;for(int i=0;i<2048;i++)n+=grid_probe_pixels[i]!=(uint16_t)tex[i];return n;
}
static unsigned font_probe_diff(RECT *r,const uint32_t *data){
 DrawSync(0);StoreImage(r,(uint32_t*)grid_probe_pixels);DrawSync(0);
 unsigned n=0;for(int i=0;i<r->w*r->h;i++)n+=grid_probe_pixels[i]!=((const uint16_t*)data)[i];return n;
}
'''+s[b:]
s=s.replace('if(!forest_mode&&calibration_tile_dirty){','if(!forest_mode&&!calibration_tile_dirty)grid_probe[0]=grid_probe_diff();\n  if(!forest_mode&&calibration_tile_dirty){grid_probe[1]=grid_probe_diff();',1)
s=s.replace('tpage=getTPage(2,0,640,0);calibration_tile_dirty=0;','tpage=getTPage(2,0,640,0);calibration_tile_dirty=0;grid_probe[2]=grid_probe_diff();',1)
s=s.replace(' if(!debug_font_dirty)return;\n TIM_IMAGE font;',' TIM_IMAGE font;',1)
s=s.replace('glyph.x=960;glyph.y=0;clut.x=960;clut.y=glyph.h;','''glyph.x=960;glyph.y=0;clut.x=960;clut.y=glyph.h;
 if(!debug_font_dirty){static unsigned once;if(!once){font_cold[0]=font_probe_diff(&glyph,font.paddr);font_cold[1]=font_probe_diff(&clut,font.caddr);once=1;}return;}
 unsigned q=font_probe_count;if(q<8){font_probe[q][0]=font_probe_diff(&glyph,font.paddr);font_probe[q][1]=font_probe_diff(&clut,font.caddr);}''',1)
s=s.replace('LoadImage(&clut,font.caddr);DrawSync(0);\n debug_font_dirty=0;','''LoadImage(&clut,font.caddr);DrawSync(0);
 if(q<8){font_probe[q][2]=font_probe_diff(&glyph,font.paddr);font_probe[q][3]=font_probe_diff(&clut,font.caddr);font_probe_count=q+1;}
 debug_font_dirty=0;''',1)
p.write_text(s)
p=d/'tests/calibration_floor_harness.c';s=p.read_text()
s=s.replace('printf("PASS real cold calibration vs post-day calibration route\\n");','''assert(argc>=8);uint8_t*ram=retro_get_memory_data(RETRO_MEMORY_SYSTEM_RAM);uint32_t *p=(uint32_t*)(ram+(strtoul(argv[4],0,16)&0x1fffff));uint32_t count=*(uint32_t*)(ram+(strtoul(argv[5],0,16)&0x1fffff));uint32_t*log=(uint32_t*)(ram+(strtoul(argv[6],0,16)&0x1fffff));uint32_t*cold=(uint32_t*)(ram+(strtoul(argv[7],0,16)&0x1fffff));
 printf("GRID VRAM cold %u dirty-before %u restored %u\\n",p[0],p[1],p[2]);assert(p[0]==0&&p[1]==2048&&p[2]==0);
 printf("FONT cold glyph %u CLUT %u restores %u\\n",cold[0],cold[1],count);assert(!cold[0]&&!cold[1]&&count==2);
 for(unsigned i=0;i<count;i++){uint32_t*m=log+i*4;printf("FONT restore %u glyph-before %u clut-before %u glyph-after %u clut-after %u\\n",i,m[0],m[1],m[2],m[3]);assert(m[0]>0&&m[1]>0&&!m[2]&&!m[3]);}
 printf("PASS real cold calibration vs post-day calibration route\\n");''',1)
p.write_text(s)

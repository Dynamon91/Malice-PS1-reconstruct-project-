"""Instrument a disposable checkout, not the retail executable, for GPU readback."""
from pathlib import Path
import sys
root=Path(sys.argv[1]);out=Path(sys.argv[2])
p=root/'src/forest_scene.h';s=p.read_text()
a=s.index('static __attribute__((noinline)) void forest_restore_face(void)')
s=s[:a]+'''/* Readback diagnostic build only; never included in the retail EXE. */
static uint16_t forest_face_probe_pixels[4096] __attribute__((aligned(4)));
static volatile uint32_t forest_face_probe[32][5];
static volatile uint32_t forest_face_probe_count;
static unsigned forest_face_probe_diff(const RECT*r,const uint16_t *src){
 DrawSync(0);StoreImage((RECT*)r,(uint32_t*)forest_face_probe_pixels);DrawSync(0);
 unsigned n=0;for(int i=0;i<4096;i++)n+=forest_face_probe_pixels[i]!=src[i];return n;
}
'''+s[a:]
s=s.replace('RECT open={704,0,64,64},blink={704,64,64,64};\n if(forest_face_dirty&1)', '''RECT open={704,0,64,64},blink={704,64,64,64};
 unsigned q=forest_face_probe_count;if(q<32){forest_face_probe[q][0]=forest_face_dirty;forest_face_probe[q][1]=forest_face_probe_diff(&open,alice_face_tex);forest_face_probe[q][2]=forest_face_probe_diff(&blink,alice_blink_tex);}
 if(forest_face_dirty&1)''',1)
s=s.replace(' forest_face_dirty=0;\n}', ''' if(q<32){forest_face_probe[q][3]=forest_face_probe_diff(&open,alice_face_tex);forest_face_probe[q][4]=forest_face_probe_diff(&blink,alice_blink_tex);forest_face_probe_count=q+1;}
 forest_face_dirty=0;
}''',1)
p.write_text(s)
s=(root/'tests/psx_harness.c').read_text();a=s.index(' #define TICKS(')
s=s[:a]+''' #define FACE_REPORT(tag) do{assert(argc>=7);uint8_t*ram=retro_get_memory_data(RETRO_MEMORY_SYSTEM_RAM);uint32_t count=*(uint32_t*)(ram+(strtoul(argv[5],0,16)&0x1fffff));uint32_t *log=(uint32_t*)(ram+(strtoul(argv[6],0,16)&0x1fffff));printf("FACE %s count %u\\n",tag,count);assert(count>0&&count<=32);for(unsigned i=0;i<count;i++){uint32_t*m=log+i*5;printf("FACE record %u dirty %u open-before %u blink-before %u open-after %u blink-after %u\\n",i,m[0],m[1],m[2],m[3],m[4]);assert(m[3]==0&&m[4]==0);} }while(0)
'''+s[a:]
s=s.replace('shot("build/cat-return-a.ppm");','shot("build/cat-return-a.ppm");FACE_REPORT("cat-return");',1)
s=s.replace('printf("PASS C daylight return restores old forest atlas\\n");','printf("PASS C daylight return restores old forest atlas\\n");FACE_REPORT("day-return");retro_unload_game();retro_deinit();return 0;',1)
out.write_text(s)

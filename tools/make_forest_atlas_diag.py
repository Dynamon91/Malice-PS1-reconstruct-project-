"""Generate an isolated GPU-readback-only checkout and diagnostic host harness."""
from pathlib import Path
import shutil,argparse
p=argparse.ArgumentParser()
p.add_argument('source',type=Path);p.add_argument('dest',type=Path);p.add_argument('--indexed',action='store_true');p.add_argument('--harness',type=Path)
a=p.parse_args();a.dest.mkdir()
for name in ('src','tests','tools','Makefile','disc.xml'):
 s=a.source/name;t=a.dest/name
 if s.is_dir():shutil.copytree(s,t)
 else:shutil.copy2(s,t)
(a.dest/'.toolchain').symlink_to((a.source/'.toolchain').resolve(),target_is_directory=True)
r=a.dest/'src';new=a.indexed
p=r/'menu_scene.h';s=p.read_text();q='static void menu_atlas_load(int is_menu){'
assert s.count(q)==1
d='''/* Diagnostic build only: compare every word actually read from GPU VRAM. */
static volatile uint32_t forest_atlas_hash,forest_atlas_count,forest_atlas_bad,title_atlas_hash,title_atlas_count,title_atlas_bad;
static void atlas_verify_vram(int title){
 unsigned width=title?128:256,height=title?192:256,rows=(sizeof dialog_pixels/sizeof dialog_pixels[0])/width;
 uint32_t h=2166136261u,bad=0;
 '''
d+=('IndexedTexture it=title?(IndexedTexture)INDEXED_TEXTURE(title_world_tex):(IndexedTexture)INDEXED_TEXTURE(forest_ground_tex);' if new else 'const uint16_t *raw=title?title_world_tex:forest_ground_tex;')
d+='''
 for(unsigned y=0;y<height;){
  unsigned n=height-y;if(n>rows)n=rows;
  RECT r={title?896:640,256+y,width,n};DrawSync(0);StoreImage(&r,(uint32_t*)dialog_pixels);DrawSync(0);
  for(unsigned j=0;j<width*n;j++){
   uint16_t w=dialog_pixels[j],want='''+('it.palette[it.indices[(size_t)y*width+j]]' if new else 'raw[(size_t)y*width+j]')+''';if(w!=want)bad++;
   h=(h^(w&255u))*16777619u;h=(h^(w>>8))*16777619u;
  }
  y+=n;
 }
 if(title){title_atlas_hash=h;title_atlas_bad+=bad;title_atlas_count++;}
 else {forest_atlas_hash=h;forest_atlas_bad+=bad;forest_atlas_count++;}
}
'''
s=s.replace(q,d+q)
a1='dialog_upload_indexed_strips(&t,(IndexedTexture)INDEXED_TEXTURE(title_world_tex));' if new else 'LoadImage(&t,(const uint32_t*)title_world_tex);DrawSync(0);'
b='dialog_upload_indexed_strips(&r,(IndexedTexture)INDEXED_TEXTURE(forest_ground_tex));' if new else 'DrawSync(0);LoadImage(&r,(const uint32_t*)forest_ground_tex);DrawSync(0);'
assert s.count(a1)==s.count(b)==1;s=s.replace(a1,a1+'atlas_verify_vram(1);').replace(b,b+'atlas_verify_vram(0);');p.write_text(s)
p=r/'calibration.c';s=p.read_text();a1='dialog_upload_indexed_strips(&g,(IndexedTexture)INDEXED_TEXTURE(forest_ground_tex));' if new else 'LoadImage(&g,(const uint32_t*)forest_ground_tex);DrawSync(0);'
assert s.count(a1)==1;s=s.replace(a1,a1+'atlas_verify_vram(0);');p.write_text(s)
if a.harness:
 src=(a.source/'tests/psx_harness.c').read_text()
 q='#define MATLAS_VRAM(tag) do{if(argc>6)'
 i=src.index(q);j=src.index('\n',i)
 src=src[:i]+'''#define MATLAS_VRAM(tag) do{if(argc>10){uint8_t*ram=retro_get_memory_data(RETRO_MEMORY_SYSTEM_RAM);uint32_t v[6];for(int i=0;i<6;i++){unsigned a=strtoul(argv[5+i],0,16)&0x1fffff;assert(ram&&a+4<=retro_get_memory_size(RETRO_MEMORY_SYSTEM_RAM));memcpy(&v[i],ram+a,4);}printf("MATLAS VRAM %s forest %08x count %u bad %u title %08x count %u bad %u\\n",tag,v[0],v[1],v[2],v[3],v[4],v[5]);}}while(0)'''+src[j:]
 for name in ('A','A-reentry'):
  q=f'shot("build/matlas-{name}.ppm");';assert src.count(q)==1;src=src.replace(q,q+f'MATLAS_VRAM("{name}");')
 a.harness.write_text(src)

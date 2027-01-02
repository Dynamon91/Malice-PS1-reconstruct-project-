from pathlib import Path
import re,sys
r=Path(sys.argv[1]);p=r/'src/day_scene.h';s=p.read_text();a=s.index('static void day_skull_ground');b=s.index('static Pos skull_pos',a);t=s[a:b]
# Old bank uses shared grass texture, marker via existing native texture tint
# would preserve green channel and fail to mark. Swap only the first two
# rows to a separate marker palette in the candidate's free VRAM region.
if 'skull_bank_tex' not in s:
 p2=r/'src/day_skull_bank_texture.h';p2.write_text('static const uint16_t skull_bank_tex_palette[1]={0x7c1f};\nstatic const uint8_t skull_bank_tex_indices[2048]={0};\n')
 s=s.replace('#include "day_skull_mesh.h"','#include "day_skull_mesh.h"\n#include "day_skull_bank_texture.h"')
 s=s.replace(' day_cliff_soil_page=getTPage(2,0,768,0);',' RECT sb={800,136,64,32};dialog_upload_indexed(&sb,(IndexedTexture)INDEXED_TEXTURE(skull_bank_tex));\n day_cliff_soil_page=getTPage(2,0,768,0);')
 a=s.index('static void day_skull_ground');b=s.index('static Pos skull_pos',a);t=s[a:b]
 q='for(int x=l;x<r;x+=260){int xe=x+260;if(xe>r)xe=r;f_texquad((Pos){x,0,z},(Pos){xe,0,z},(Pos){x,0,ze},(Pos){xe,0,ze},0,0,63,63);}'
 z='for(int x=l;x<r;x+=260){int xe=x+260;if(xe>r)xe=r;if(z<3980){tpage=getTPage(2,0,768,0);f_texquad((Pos){x,0,z},(Pos){xe,0,z},(Pos){x,0,ze},(Pos){xe,0,ze},32,136,95,167);tpage=groundpage;}else f_texquad((Pos){x,0,z},(Pos){xe,0,z},(Pos){x,0,ze},(Pos){xe,0,ze},0,0,63,63);}'
 assert q in t;p.write_text(s[:a]+t.replace(q,z)+s[b:])
else:
 p2=r/'src/day_skull_bank_texture.h';s2=p2.read_text();m=re.search(r'(static const uint16_t skull_bank_tex_palette\[\d+\][^=]*=\{)(.*?)(\};)',s2,re.S);assert m;p2.write_text(s2[:m.start(2)]+re.sub(r'0x[0-9a-fA-F]+','0x7c1f',m.group(2))+s2[m.end(2):])

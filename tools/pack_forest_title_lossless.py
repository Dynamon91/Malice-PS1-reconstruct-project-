"""Losslessly index the original native forest and title 16-bit atlases."""
from pathlib import Path
import argparse,io,re
from pack_indexed import write_indexed
p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('destination',type=Path);a=p.parse_args()
for f,name,count in (('forest_textures.h','forest_ground_tex',65536),('title_world_texture.h','title_world_tex',24576)):
 text=(a.source/f).read_text()
 m=re.search(r'static const uint16_t '+name+r'\['+str(count)+r'\][^{]*\{(.*?)\};',text,re.S);assert m,name
 words=[int(v,16) for v in re.findall(r'0x[0-9a-fA-F]{4}',m.group(1))]
 assert len(words)==count
 buf=io.StringIO();write_indexed(buf,name,words)
 (a.destination/f).write_text(text[:m.start()]+buf.getvalue().rstrip('\n')+text[m.end():])

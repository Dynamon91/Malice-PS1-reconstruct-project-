"""Combine existing independently generated cone and cliff words losslessly."""
from pathlib import Path
import re
from pack_indexed import write_indexed
def decode(name):
 s=Path(f'src/day_intro_{name}_texture.h').read_text()
 def ar(s,k):
  return re.search(rf'{k}\[\d+\][^=]*=\{{(.*?)\}};',s,re.S).group(1)
 palette=[int(t,16) for t in re.findall(r'0x[0-9a-f]{4}',ar(s,f'day_intro_{name}_atlas_palette'))]
 ind=[int(t,16) for t in re.findall(r'0x[0-9a-f]{2}',ar(s,f'day_intro_{name}_atlas_indices'))]
 assert len(ind)==32*64
 return [palette[i] for i in ind]
a,b=decode('cone'),decode('cliff')
words=[v for y in range(64) for t in (a,b) for v in t[y*32:(y+1)*32]]
with Path('src/day_intro_scene_atlas.h').open('w') as f:
 f.write('/* Exact combined 64x64 native cone and scenic cliff material. */\n');write_indexed(f,'day_intro_scene_atlas',words)

"""Independent native grass material for the documented daylight island terrain."""
from pathlib import Path
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter
import numpy as np,re
p=Path('src/day_textures.h');s=p.read_text()
a=s.index('{');b=s.index('};',a)
words=[int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',s[a:b])]
assert len(words)==24576
rng=np.random.default_rng(150715)
def field(sigma,amp):
 q=gaussian_filter(rng.normal(size=(64,64)),sigma,mode='wrap');return q*amp/q.std()
fine=field(.75,3.8);broad=field(3.2,8.0);patch=field(6,5)
# C715 C728: subdued dark emerald with subtle blue-green and muted
# leafy marks. All values are independently chosen, no video pixels.
rgb=np.stack([12+.36*broad+.28*fine,66+broad+patch+fine,22+.62*broad+.48*fine],2)
im=Image.fromarray(np.uint8(np.clip(rgb,0,255)),'RGB')
d=ImageDraw.Draw(im)
for _ in range(72):
 x,y=map(int,rng.integers(0,64,2));dx=int(rng.integers(-2,3));l=int(rng.integers(2,5));v=int(rng.integers(56,91))
 for ox in (-64,0,64):
  for oy in (-64,0,64):
   d.polygon([(x+ox,y+oy),(x+dx+ox,y-l+oy),(x+dx+2+ox,y-l//2+oy)],fill=(v//5,v,v//3))
   d.line([(x+ox,y+oy),(x+dx+ox,y-l+oy)],fill=(v//7,max(28,v-20),v//4),width=1)
for y in range(64):
 for x in range(64):
  rr,gg,bb=im.getpixel((x,y));words[y*128+x]=(rr>>3)|((gg>>3)<<5)|((bb>>3)<<10)
body='{\n'+''.join(','.join('0x%04x'%v for v in words[i:i+16])+',\n' for i in range(0,len(words),16))
p.write_text(s[:a]+body+s[b:]);Path('build').mkdir(exist_ok=True);im.save('build/day-grass-material.png')

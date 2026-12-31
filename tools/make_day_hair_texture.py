"""Independent native red hair atlas, calibrated visually to PS1 stills/C730."""
from PIL import Image,ImageDraw
from random import Random
from math import sin,pi
from pathlib import Path
rng=Random(44199)
im=Image.new('RGB',(64,64))
# Soft low-frequency asymmetric streaks rather than a flat surface or high
# frequency fake detail. Broad red orange lobes and amber highlight ribbons.
for y in range(64):
 for x in range(64):
  t=(x+4*sin(y*pi/45)+2*sin(y*pi/22))/64
  l=0.5+0.5*sin(t*6*pi+0.3)
  broad=0.5+0.5*sin(t*2*pi-0.8)
  gloss=max(0,1-abs(y-19)/34)*(l**3)
  grain=rng.randrange(-4,5)
  im.putpixel((x,y),(min(255,int(152+56*l+24*broad+22*gloss)+grain),max(0,int(37+26*l+17*broad+27*gloss)+grain),max(0,int(8+5*l+8*gloss))))
d=ImageDraw.Draw(im)
for x in [9,31,53]:
 d.line([(x,4),(x+3,14),(x+1,28),(x-2,41)],fill='#ee681c',width=2)
 d.line([(x-2,6),(x,16),(x-2,26)],fill='#f48629',width=1)
Path('build').mkdir(exist_ok=True)
im.save('build/day_alice_hair.png')
pix=[(r>>3)|((g>>3)<<5)|((b>>3)<<10) for r,g,b in im.getdata()]
with open('src/day_alice_hair_texture.h','w') as f:
 f.write('/* Independent C normal-form swept hair RGB555 atlas. */\nstatic const uint16_t day_alice_hair[4096] __attribute__((aligned(4)))={\n')
 for i in range(0,len(pix),16): f.write(','.join('0x%04x'%v for v in pix[i:i+16])+',\n')
 f.write('};\n')

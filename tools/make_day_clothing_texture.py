"""Independent native PS1-era cloth/boot material study, based on C and stills."""
from PIL import Image,ImageDraw
from random import Random
from math import sin,exp,pi
from pathlib import Path
rng=Random(45199)
im=Image.new('RGB',(64,64))
# 32x32 blue cloth and ivory fabric; restrained broad painted folds,
# not a modern woven/noise filter. Native resolution is the final resolution.
for y in range(32):
 for x in range(32):
  ridge=exp(-((x-(12+3*sin(y*pi/20)))/5)**2)
  valley=exp(-((x-(23-3*sin(y*pi/19)))/4)**2)
  wrinkle=0.5+0.5*sin((y+2*sin(x*pi/12))*pi/10)
  n=rng.randrange(-3,4)
  im.putpixel((x,y),(max(8,int(23+13*ridge-6*valley+n)),max(25,int(55+31*ridge-13*valley+6*wrinkle+n)),min(255,int(171+53*ridge-28*valley+8*wrinkle+n))))
  f=exp(-((x-(10+3*sin(y*pi/24)))/7)**2);shadow=exp(-((x-26)/7)**2)
  im.putpixel((32+x,y),(min(255,int(228+21*f-19*shadow)+n),min(255,int(223+18*f-20*shadow)+n),min(255,int(206+17*f-20*shadow)+n)))
# Four 16x32 boot panels: sole, blue upper, teal band, pale toe cap.
pal=[(227,226,204),(28,65,191),(53,196,224),(211,232,218)]
for tile,(rr,gg,bb) in enumerate(pal):
 for y in range(32):
  for x in range(16):
   broad=0.5+0.5*sin((x+1)*pi/17)
   bend=0.5+0.5*sin((y+1)*pi/33)
   n=rng.randrange(-2,3)
   factor=0.87+0.13*broad+0.08*bend
   im.putpixel((tile*16+x,y+32),tuple(max(0,min(255,int(v*factor)+n)) for v in (rr,gg,bb)))
# Subtle edge and a single blue upper panel crease, only material motifs.
d=ImageDraw.Draw(im)
d.line((0,60,15,60),fill='#b9bcad',width=1)
d.line([(17,34),(20,44),(23,52),(27,58)],fill='#183aa2',width=1)
d.line((33,34,46,34),fill='#83e5ed',width=1)
d.line((49,57,62,57),fill='#b3c9c4',width=1)
# Unused fourth boot/reserve panel: independent tapered Bat shaft.
# The other five material panels, boot details and random sequence remain exact.
for y in range(32):
 for x in range(16):
  t=y/31
  fold=.5+.5*sin((x+1.6*sin(y*pi/23))*pi/8)
  streak=.5+.5*sin((x*3+2*sin(y*pi/19))*pi/12)
  q=.73+.22*fold+.09*streak
  im.putpixel((48+x,32+y),(int((133+22*t)*q),int((100+35*t)*q),int((34+11*t)*q)))
Path('build').mkdir(exist_ok=True)
im.save('build/day_alice_clothing.png')
pix=[(r>>3)|((g>>3)<<5)|((b>>3)<<10) for r,g,b in im.getdata()]
with open('src/day_alice_clothing_texture.h','w') as f:
 f.write('/* Independent RGB555 blue cloth, white fabric and boot material atlas. */\nstatic const uint16_t day_alice_clothing[4096] __attribute__((aligned(4)))={\n')
 for i in range(0,len(pix),16): f.write(','.join('0x%04x'%v for v in pix[i:i+16])+',\n')
 f.write('};\n')

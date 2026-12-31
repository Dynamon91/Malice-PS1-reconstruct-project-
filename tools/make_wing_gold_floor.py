"""Independent golden ground-surface motif from source C248.
Irregular concentric woodlike streaks; no source pixels/material copied."""
import math,random,numpy as np
from pathlib import Path
from PIL import Image
from pack_texture import write_packed
rng=random.Random(61148);im=Image.new('RGB',(64,64));pix=im.load()
for y in range(64):
 for x in range(64):
  dx=x-31.5;dy=y-31.5;r=math.hypot(dx,dy);a=math.atan2(dy,dx)
  if r>31.5:continue
  rr=r+2.8*math.sin(a*3+r*.16)+1.4*math.sin(a*6-r*.21)+.5*math.sin(x*.45+y*.6)
  ring=(.5+.5*math.sin(rr*1.35+.4*math.sin(a*8)))**2
  streak=(.5+.5*math.cos(a*17+r*.59))**5
  grain=math.sin(x*.48+y*.27)*9+math.sin(x*.91-y*.46)*5+rng.uniform(-9,9)
  edge=max(0,min(1,(32-r)/4))
  R=round((204+35*ring+12*streak+6*grain/5)*(.35+.65*edge))
  G=round((158+61*ring+23*streak+grain)*(.30+.70*edge))
  B=round((10+30*ring+grain*.4)*(.2+.8*edge))
  pix[x,y]=(max(8,min(255,R)),max(0,min(255,G)),max(0,min(255,B)))
q=np.array(im,dtype=np.uint16)
with Path('src/wing_gold_floor.h').open('w') as f:
 f.write('/* Independent native golden ground motif, no recovered asset. */\n')
 write_packed(f,'wing_gold_floor_tex',((q[:,:,0]>>3)|((q[:,:,1]>>3)<<5)|((q[:,:,2]>>3)<<10)).ravel())
im.save('build/wing-gold-floor.png')

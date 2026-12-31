"""Independent native moss bark and dark teal woodland floor.
C174--218/230 local color/silhouette cues only, no source pixels."""
from pathlib import Path
import math,re
import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image
p=Path('src/wing_textures.h');s=p.read_text()
a=s.index('static const uint16_t wing_atlas_tex');b=s.index('};',a)+2
old=s[a:b];words=[int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',old)]
assert len(words)==128*128
rng=np.random.default_rng(611112)
y,x=np.mgrid[:64,:64]
def field(sig):
 q=gaussian_filter(rng.normal(size=(64,64)),sig,mode='wrap');return q/max(q.std(),1e-6)
fine=field(.65);med=field(2.4);broad=field(5)
# Mossy floor: irregular teal stone/soil cells and short mottled marks.
floor=np.zeros((64,64,3),float)
floor[:,:,0]=14+3*fine+4*med
floor[:,:,1]=83+11*med+10*broad+4*fine
floor[:,:,2]=72+12*med+8*broad+4*fine
# Broad irregular dark crevices instead of straight green vertical stripes.
bend=2.8*np.sin(y*np.pi/32)+1.2*np.sin(y*np.pi/16+.6)+med*.5
ridge=np.cos((x+bend)*np.pi/8)+.4*np.cos((x-bend*.6)*np.pi/4+.75)
moss=np.clip(.54+.2*med+.3*broad+.18*ridge,0,1)
crease=np.clip((.7-ridge)*.5,0,.9)
bark=np.zeros((64,64,3),float)
bark[:,:,0]=8+20*moss+5*fine
bark[:,:,1]=15+92*moss*(1-.45*crease)+10*med+4*fine
bark[:,:,2]=3+17*moss+4*fine
for tile,offset in [(floor,0),(bark,64)]:
 q=np.clip(tile,0,255).astype(np.uint8)
 for yy in range(64):
  for xx in range(64):
   red,green,blue=map(int,q[yy,xx]);w=(red>>3)|((green>>3)<<5)|((blue>>3)<<10)
   words[yy*128+xx+offset]=w or 0x8000
header=old[:old.index('{')+1]+'\n'
for i in range(0,len(words),16):header+=','.join(f'0x{x:04x}' for x in words[i:i+16])+',\n'
header+='};'
p.write_text(s[:a]+header+s[b:])
Image.fromarray(np.concatenate([np.clip(floor,0,255),np.clip(bark,0,255)],axis=1).astype('uint8')).save('build/wing-forest-material.png')

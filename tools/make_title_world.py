"""New 128x128 procedural materials, guided by V2/C title geometry."""
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter
import numpy as np
rng=np.random.default_rng(1326)
Y,X=np.mgrid[:64,:64]
n=gaussian_filter(rng.normal(size=(64,64)),.65)*13
ridges=np.cos(X*.52+np.sin(Y*.05)*1.3)+.35*np.cos(X*1.14-Y*.03)
def tile(r,g,b):
 return Image.fromarray(np.uint8(np.clip(np.stack(np.broadcast_arrays(r,g,b),2),0,255)),'RGB')
stone=tile(34+17*ridges+n,72+24*ridges+n,80+23*ridges+n)
orn=tile(18+n*.6,52+n,56+n)
d=ImageDraw.Draw(orn)
for i in [3,60]:
 d.line((i,0,i,63),fill='#a29045',width=2)
for i in [6,57]:
 d.line((i,0,i,63),fill='#536e58',width=2)
for cy in (16,47):
 for cx in (16,47):
  for r in (12,8,4):
   d.arc((cx-r,cy-r,cx+r,cy+r),20,330,fill='#6caa9d',width=2)
  d.line((cx,cy-3,cx+3,cy+3),fill='#b9cea0',width=1)
wood=tile(113+28*ridges+n,75+18*ridges+n,21+6*ridges+n*.4)
d=ImageDraw.Draw(wood)
for j in range(0,64,16):d.line((0,j,63,j),fill='#4c341b',width=1)
floor=tile(79+n,68+n,26+n*.3)
d=ImageDraw.Draw(floor)
d.rectangle((2,2,61,61),outline='#a19352',width=2)
d.rectangle((8,8,55,55),outline='#76693b',width=2)
d.polygon([(32,12),(50,32),(32,52),(14,32)],outline='#bdad63',width=2)
d.ellipse((26,26,38,38),outline='#c0b372',width=2)
a=Image.new('RGB',(128,192))
for pos,im in zip(((0,0),(64,0),(0,64),(64,64)),(stone,orn,wood,floor)):a.paste(im,pos)
# A new moon-face effect, not sampled from source video. Soft diffuse facial relief.
Xn=(X-31.5)/31.5;Yn=(Y-31.5)/31.5
rad=np.sqrt(Xn**2+Yn**2);mask=rad<.97
base=np.sqrt(np.clip(1-rad**2,0,1))
shadow=np.exp(-((Xn+.35)**2/.033+(Yn+.18)**2/.013))+np.exp(-((Xn-.35)**2/.033+(Yn+.18)**2/.013))
shadow+=.6*np.exp(-((Xn)**2/.020+(Yn-.31)**2/.009))
shadow+=.3*np.exp(-((Xn-.09)**2/.006+(Yn-.06)**2/.08))
l=np.clip(.76+.22*base-.29*shadow,0,1)*mask
moon=tile(l*226,l*247,np.minimum(255,l*256+mask*14))
a.paste(moon,(0,128))
a.save('build/title-world-atlas.png')
v=np.asarray(a,np.uint16);q=((v[:,:,0]>>3)|((v[:,:,1]>>3)<<5)|((v[:,:,2]>>3)<<10)).ravel()
with open('src/title_world_texture.h','w') as f:
 f.write('/* Independent title world material atlas. */\nstatic const uint16_t title_world_tex[24576] __attribute__((aligned(4)))={\n')
 for i in range(0,len(q),16):f.write(','.join(f'0x{x:04x}' for x in q[i:i+16])+',\n')
 f.write('};\n')

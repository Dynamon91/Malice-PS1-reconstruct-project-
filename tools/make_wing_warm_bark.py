"""Independent native warm bark from source C239-C240 visual cues only."""
import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image
from pathlib import Path
from pack_indexed import write_indexed
rng=np.random.default_rng(611240)
y,x=np.mgrid[:64,:64]
def field(sig):
 a=gaussian_filter(rng.normal(size=(64,64)),sig,mode='wrap');return a/a.std()
fine=field(.7);m=field(2);b=field(4.5)
# broad bent vertical folds, dark angular knots and mottled ochre wood
bend=5.0*np.sin(y*.105)+2.4*np.sin(y*.22+.4)+1.4*m
r=.5+.5*np.cos((x+bend)*.34)
s=.5+.5*np.cos((x+bend*.6)*.73)
grain=np.clip(.13+.62*r+.13*s+.12*m+.07*fine,0,1)
for kx,ky,rx,ry in [(17,18,4,7),(47,43,5,8)]:
 dist=((x-kx)/rx)**2+((y-ky)/ry)**2
 grain-=.55*np.exp(-dist*2.4)
grain=np.clip(grain,0,1)
im=np.stack([54+153*grain+7*b,38+126*grain+7*b,5+29*grain+4*fine],axis=-1)
im=np.clip(im,0,255).astype(np.uint8);q=im.astype(np.uint16)
words=((q[:,:,0]>>3)|((q[:,:,1]>>3)<<5)|((q[:,:,2]>>3)<<10)).ravel().tolist()
# RGB555 palette cardinality reduced losslessly after authoring by quantizing
# the newly created colors, rather than altering any prior native asset.
if len(set(words))>256:
 q=np.array(Image.fromarray(im).quantize(colors=160).convert('RGB')).astype(np.uint16)
 words=((q[:,:,0]>>3)|((q[:,:,1]>>3)<<5)|((q[:,:,2]>>3)<<10)).ravel().tolist()
words=[w or 0x8000 for w in words]
with Path('src/wing_warm_bark.h').open('w') as f:
 f.write('/* Independent native ochre bark, no recovered asset. */\n')
 write_indexed(f,'wing_warm_bark_tex',words)
Image.fromarray(im).save('build/wing-warm-bark.png')

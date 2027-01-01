"""Original brown/olive bark material, based on C590/C592/C596 appearance, not sampled pixels."""
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image
from pack_indexed import write_indexed
rng=np.random.default_rng(180590)
y,x=np.mgrid[:64,:64]
def field(sig):
 a=gaussian_filter(rng.normal(size=(64,64)),sig,mode='wrap');return a/a.std()
# Interlaced bent grain with irregular lengths, varying widths and breaks.
m=field((3.5,1.3));b=field((6,3));fine=field((.9,.55));vertical=field((5,.8))
bend=2.9*np.sin(y*.13)+2.4*np.sin(y*.28+.7)+1.8*b
ridge=.5+.5*np.cos((x+bend)*.47+.4*m)
secondary=.5+.5*np.cos((x+bend*.8)*.88+1.4*vertical)
grain=np.clip(.39+.36*ridge+.15*secondary+.16*vertical+.12*m+.07*fine,0,1)
for kx,ky,rx,ry in [(15,20,3.8,9),(42,45,5,11),(54,13,3,7)]:
 d=((x-kx)/rx)**2+((y-ky)/ry)**2
 grain-=.42*np.exp(-d*1.6)
grain=np.clip(grain,0,1)
rgb=np.stack([37+57*grain+5*b+2*fine,26+42*grain+4*b+2*fine,2+11*grain+2*fine],axis=2)
rgb=np.uint8(np.clip(rgb,0,255));q=rgb.astype(np.uint16)
words=((q[:,:,0]>>3)|((q[:,:,1]>>3)<<5)|((q[:,:,2]>>3)<<10)).ravel().tolist()
if len(set(words))>256:
 q=np.array(Image.fromarray(rgb).quantize(colors=160).convert('RGB')).astype(np.uint16)
 words=((q[:,:,0]>>3)|((q[:,:,1]>>3)<<5)|((q[:,:,2]>>3)<<10)).ravel().tolist()
words=[w or 0x8000 for w in words]
with Path('src/day_trunk_bark_texture.h').open('w') as f:
 f.write('/* Independently authored irregular brown/olive day tree bark. */\n')
 write_indexed(f,'day_trunk_bark_tex',words)
Image.fromarray(rgb).save('build/day-trunk-bark.png')

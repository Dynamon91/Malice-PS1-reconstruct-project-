"""Independent C242 stump texture: warm fissured bark and olive cut wood."""
from pathlib import Path
import math
import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image
from pack_texture import write_packed
rng=np.random.default_rng(611242)
y,x=np.mgrid[:64,:32]
a=gaussian_filter(rng.normal(size=(64,32)),(.7,.5),mode='wrap');a/=a.std()
b=gaussian_filter(rng.normal(size=(64,32)),(2.4,1.3),mode='wrap');b/=b.std()
bend=2*np.sin(y*.15)+1.2*np.sin(y*.31+x*.1)+.5*b
ridge=np.clip((.55+.45*np.cos((x+bend)*1.12)+.19*b),0,1)
n=np.clip(ridge*.85+.12*a+.17,0,1)
side=np.stack([25+151*n+10*a,4+40*n+5*a,3+24*n+3*a],axis=-1)
xx=(x-15.5)*2;yy=y-31.5
r=np.hypot(xx,yy);th=np.arctan2(yy,xx)
ring=.5+.5*np.cos(r*.77+np.sin(th*5)*1.1+.4*b)
m=np.clip(.54+.24*b+.15*a,0,1)
top=np.stack([18+22*ring+12*m,25+36*m+10*ring,4+20*m+6*ring],axis=-1)
im=np.clip(np.concatenate([side,top],axis=1),0,255).astype(np.uint8)
q=im.astype(np.uint16);words=((q[:,:,0]>>3)|((q[:,:,1]>>3)<<5)|((q[:,:,2]>>3)<<10)).ravel()
words[words==0]=0x8000
with Path('src/wing_stump_texture.h').open('w') as f:
 f.write('/* Independent native stump material, no source pixels. */\n')
 write_packed(f,'wing_stump_tex',words)
Image.fromarray(im).save('build/wing-stump-texture.png')

"""Independent native body material from C751/753/759 colour observations.
No source pixels; only the 64x64 body atlas is replaced."""
from pathlib import Path
import numpy as np,re,io
from PIL import Image
from scipy.ndimage import gaussian_filter
from pack_indexed import write_indexed
rng=np.random.default_rng(263)
y,x=np.mgrid[:64,:64];u=x/64;v=y/63;phase=2*np.pi*u
b=gaussian_filter(rng.normal(size=(64,64)),2.0,mode='wrap');b/=b.std()
n=gaussian_filter(rng.normal(size=(64,64)),.65,mode='wrap');n/=n.std()
# Burnt red and ochre/brown facets, darker towards the lower edge.
lit=(.5+.5*np.cos(phase-1.6));patch=.5+.5*np.sin(v*5.7+phase*.6)
streak=np.exp(-((v-(.56+.04*np.sin(phase*3)))**2)/.022)
red=66+48*lit+14*patch-11*v+8*b+3*n+27*lit**5
green=10+13*(1-lit)+12*patch+15*streak+6*b+2*n
blue=3+5*patch+3*b+1.3*n
rgb=np.stack([red,green,blue],axis=-1)
# Asymmetric olive/lime irregular patches, not geometric stamped circles.
for cx,cy,rx,ry,strength in [(13,22,6,9,1.0),(46,25,7,10,.94),(29,44,4,5,.36),(59,42,4,6,.35),(5,47,3,7,.28),(30,14,3,4,.30)]:
 dx=((x-cx+32)%64)-32;dy=y-cy
 z=np.hypot((dx-.25*dy)/rx,dy/ry)
 edge=np.clip((1.02-z+.21*b+.11*np.sin(dx*.8+dy*.3))/.13,0,1)*strength
 if strength>.9:edge*=1-.76*np.exp(-((dx-rx*.63)**2+(dy+ry*.35)**2)/3.2)
 # broken edges and broad lighter green interior
 col=np.stack([70+42*lit+9*b,145+67*lit+12*b,13+18*lit+4*b],axis=-1)
 rgb=rgb*(1-edge[...,None])+col*edge[...,None]
rgb=np.uint8(np.clip(rgb,0,255));im=Image.fromarray(rgb)
# Native bounded palette, avoiding dither speckling; quantize then pack.
im=im.quantize(colors=160,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
a=np.array(im,dtype=np.uint16)>>3;words=a[:,:,0]|(a[:,:,1]<<5)|(a[:,:,2]<<10);words=np.maximum(words,1)
p=Path('src/day_textures.h');s=p.read_text();pat=r'static const uint16_t day_bird_body_tex_palette\[\d+\].*?\};\s*static const uint8_t day_bird_body_tex_indices\[4096\].*?\};'
m=re.search(pat,s,re.S);assert m
o=io.StringIO();write_indexed(o,'day_bird_body_tex',words.ravel().tolist());p.write_text(s[:m.start()]+o.getvalue().rstrip()+s[m.end():]);Path('build').mkdir(exist_ok=True);im.save('build/bird-body-material-v263.png')

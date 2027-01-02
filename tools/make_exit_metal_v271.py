"""Independently authored hammered copper from C770/C772 colour/shape observations.
No source pixels embedded; replace only the 64x64 local exit metal tile.
"""
from pathlib import Path
import numpy as np,re,sys
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path('src/day_textures.h')
s=p.read_text();rng=np.random.default_rng(271)
y,x=np.mgrid[0:64,0:64]
# Low irregular patina and wavy oxidized seam, subtle coarse bronze grain.
noise=rng.normal(0,3.8,(64,64))
grain=6*np.sin(x*.31+y*.12)+4*np.sin(y*.34-x*.13)+3*np.sin(x*.18+y*.53)+noise
patina=14*np.sin(x*.105+y*.17)+7*np.cos(x*.29-y*.23)
outer=20*np.exp(-((y-5-1.3*np.sin(x*.17))/3.5)**2)
inner=100*np.exp(-((y-60-.7*np.sin(x*.23))/2.1)**2)
dark=25*np.exp(-((y-1)/2.0)**2)+20*np.exp(-((y-50-1.4*np.sin(x*.11))/5.5)**2)
r=112+grain+patina+outer+inner-dark
g=34+grain*.42+patina*.27+outer*.55+inner*.78-dark*.48
b=10+grain*.17+patina*.05+outer*.2+inner*.35-dark*.12
# Irregular warm hammered studs visible around the original rim.
for xx,yy,rx,ry,amp in [(6,29,4.5,5.1,138),(21,33,5.2,4.5,152),(39,30,5.0,4.8,126),(55,34,4.4,5.1,145)]:
 d=((x-xx)/rx)**2+((y-yy)/ry)**2
 halo=np.exp(-d*.65);shine=np.exp(-(((x-xx+.9)/(rx*.92))**2+((y-yy+.8)/(ry*.83))**2))
 r+=amp*shine-15*halo;g+=amp*.88*shine-7*halo;b+=amp*.44*shine
# Occasional little copper scuffs, no repeated rectangles.
for xx,yy in ((12,13),(27,47),(45,17),(60,44)):
 k=18*np.exp(-(((x-xx)/3)**2+((y-yy)/1.4)**2));r+=k;g+=k*.52;b+=k*.2
a=np.stack((r,g,b),-1);a=np.clip(np.round(a/8),0,31).astype(np.uint16)
words=(a[:,:,0]|(a[:,:,1]<<5)|(a[:,:,2]<<10)).ravel()
# Bound palette while retaining broad colour variations and bright edges.
palette,counts=np.unique(words,return_counts=True)
if len(palette)>256:
 keep=palette[np.argsort(-counts,kind='stable')[:256]]
 w=words.astype(int);k=keep.astype(int)
 rgb=lambda v: np.stack((v&31,(v>>5)&31,(v>>10)&31),axis=-1)
 dist=((rgb(w)[:,None,:]-rgb(k)[None,:,:])**2).sum(axis=2)
 words=keep[np.argmin(dist,axis=1)]
palette,ind=np.unique(words,return_inverse=True)
assert len(palette)<=256 and len(ind)==4096 and np.all(palette!=0)
fmt=lambda a: ',\n'.join(','.join(f'0x{x:04x}' for x in a[i:i+16]) for i in range(0,len(a),16))
fmt8=lambda a: ',\n'.join(','.join(f'0x{x:02x}' for x in a[i:i+32]) for i in range(0,len(a),32))
new=f'static const uint16_t day_exit_metal_tex_palette[{len(palette)}] __attribute__((aligned(4)))={{\n{fmt(palette)}\n}};\nstatic const uint8_t day_exit_metal_tex_indices[4096] __attribute__((aligned(4)))={{\n{fmt8(ind)}\n}};'
pat=r'static const uint16_t day_exit_metal_tex_palette\[\d+\].*?\};\s*static const uint8_t day_exit_metal_tex_indices\[4096\].*?\};'
s,n=re.subn(pat,lambda _:new,s,flags=re.S);assert n==1;p.write_text(s)
print('authored RGB555 copper tile',len(palette),'palette entries')

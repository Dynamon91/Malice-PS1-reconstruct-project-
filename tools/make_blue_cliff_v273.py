"""Independent dark blue sedimentary cliff material, source C731/745/757/770/772.
No source pixels embedded. Broad uneven layers and shadowed recesses.
Only day_cliff_tex 64x64 indexed RGB555.
"""
from pathlib import Path
import numpy as np,re,sys
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path('src/day_textures.h')
s=p.read_text();rng=np.random.default_rng(273);y,x=np.mgrid[0:64,0:64]
# Smooth variable layer shifts, irregular wider blue shelves instead of repeating
# high-frequency waviness. Texture is periodic at edge to avoid obvious seams.
phase=y+1.6*np.sin(x*2*np.pi/64)+.9*np.sin(x*4*np.pi/64+0.9)+1.8*np.sin(x*2*np.pi/64+y*4*np.pi/64)
p0=phase%64
strata=np.zeros_like(phase,dtype=float);shadow=np.zeros_like(strata)
for pos,width,amp in [(3,4.4,20),(17,6.1,25),(36,4.8,19),(53,7.2,25)]:
 d=(p0-pos+32)%64-32
 strata+=amp*np.exp(-(d/width)**2)
 shadow+=15*np.exp(-(((p0-(pos+7)+32)%64-32)/2.8)**2)
broad=7*np.sin(x*2*np.pi/64+y*2*np.pi/64)+4*np.cos(x*4*np.pi/64-y*2*np.pi/64)
detail=2.2*np.sin(x*.52+y*.47)+1.6*np.cos(x*.29-y*.31)+rng.normal(0,1.8,(64,64))
# Near-black seams and subdued indigo faces, source has little red.
b=33+strata-shadow+broad+detail;g=7+strata*.31-shadow*.25+broad*.31+detail*.28;r=2+strata*.10-shadow*.06+broad*.15+detail*.1
a=np.stack((r,g,b),-1);a=np.clip(np.round(a/8),0,31).astype(np.uint16)
words=(a[:,:,0]|(a[:,:,1]<<5)|(a[:,:,2]<<10)).ravel();words[words==0]=np.uint16(0x0400) # opaque near-black navy, no transparent holes
palette,ind=np.unique(words,return_inverse=True);assert len(palette)<=256 and len(ind)==4096 and np.all(palette!=0)
fmt=lambda a: ',\n'.join(','.join(f'0x{x:04x}' for x in a[i:i+16]) for i in range(0,len(a),16))
fmt8=lambda a: ',\n'.join(','.join(f'0x{x:02x}' for x in a[i:i+32]) for i in range(0,len(a),32))
new=f'static const uint16_t day_cliff_tex_palette[{len(palette)}] __attribute__((aligned(4)))={{\n{fmt(palette)}\n}};\nstatic const uint8_t day_cliff_tex_indices[4096] __attribute__((aligned(4)))={{\n{fmt8(ind)}\n}};'
s,n=re.subn(r'static const uint16_t day_cliff_tex_palette\[\d+\].*?\};\s*static const uint8_t day_cliff_tex_indices\[4096\].*?\};',lambda _:new,s,flags=re.S);assert n==1;p.write_text(s)
print('authored blue cliff tile',len(palette),'palette entries')

"""Preview deterministic native water transition tiles (runtime-generated).

No new static texture storage; perform the same fixed-point RGB555 blend
from the existing native atlas as day_water_fades_load().
"""
from pathlib import Path
import re,hashlib
import numpy as np
from PIL import Image
s=Path('src/day_textures.h').read_text()
m=re.search(r'day_atlas_tex\[\d+\].*?\{(.*?)\};',s,re.S)
a=np.array([int(v,16) for v in re.findall(r'0x[0-9a-f]{4}',m.group(1))],dtype=np.uint16).reshape(192,128)
water=a[64:128,:64].copy()
rgb=np.stack([water&31,(water>>5)&31,(water>>10)&31],2).astype(np.int64)
clear=np.array([1,8,22],dtype=np.int64)
t=(np.arange(64,dtype=np.int64)*4096+31)//63
blend=((t*t)>>12)*(3*4096-2*t)>>12
for name,source,alpha,inner,outer in [
 ('east',rgb[:,::-1],blend[None,:,None],(slice(None),0),(slice(None),-1)),
 ('west',rgb,blend[None,:,None],(slice(None),0),(slice(None),-1)),
 ('south',rgb[::-1,:],blend[:,None,None],(0,slice(None)),(-1,slice(None))),
 ('north',rgb,blend[:,None,None],(0,slice(None)),(-1,slice(None)))]:
    c=((source*(4096-alpha)+clear*alpha+2048)>>12).astype(np.uint16)
    p=c[:,:,0]|(c[:,:,1]<<5)|(c[:,:,2]<<10)
    edge={'east':water[:,-1],'west':water[:,0],'south':water[-1,:],'north':water[0,:]}[name]
    assert np.array_equal(p[inner],edge)
    assert np.all(p[outer]==(1|(8<<5)|(22<<10)))
    raw=p.astype('<u2').tobytes();h=2166136261
    for b in raw:h=((h^b)*16777619)&0xffffffff
    c=np.stack([(p&31)*255//31,((p>>5)&31)*255//31,((p>>10)&31)*255//31],2).astype(np.uint8)
    Image.fromarray(c,'RGB').save(Path(f'build/day-water-fade-{name}.png'))
    print(name,f'{h:08x}',hashlib.sha256(raw).hexdigest())

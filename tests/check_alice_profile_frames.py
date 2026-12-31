"""Checks projected eye visibility from the native angular face mesh."""
from pathlib import Path
from PIL import Image
import numpy as np
root=Path(__file__).resolve().parents[1]
def iris(view,box):
 a=np.asarray(Image.open(root/f'build/day-model-{view}.ppm').convert('RGB').crop(box),dtype=np.int16)
 r,g,b=a.transpose(2,0,1)
 # Exclude dark green background; require colored iris rather than terrain.
 m=(g>r+15)&(g>b+15)&(g>65)&(r>15)&(b>15)
 y,x=np.where(m)
 return m,int(m.sum()),int(np.ptp(x)+1),int(np.ptp(y)+1)
m,n,w,h=iris('side',(136,84,163,112))
assert n>=35 and w>=7 and h>=10,(n,w,h)
print(f'PASS near eye in side profile: {n} green-class pixels, {w}x{h} span')
m,n,w,h=iris('front-quarter',(140,85,180,112))
assert n>=65 and w>=18 and h>=12,(n,w,h)
print(f'PASS eyes at front three-quarter angle: {n} green-class pixels, {w}x{h} span')
m,n,w,h=iris('face-open',(145,88,174,108))
assert m[:,:14].sum()>25 and m[:,14:].sum()>25 and n>=65 and w>=24,(n,w,h)
print(f'PASS frontal eye continuity: {m[:,:14].sum()} left, {m[:,14:].sum()} right, span {w}x{h}')

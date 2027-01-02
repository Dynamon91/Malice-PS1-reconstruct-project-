#!/usr/bin/env python3
"""Approximate local source comparison for two visible three-quarter eye
poses. Green core centroids normalized by mean green-core height. Camera
angles and source lighting differ, so this is not an exact match or score.
Source frames are separately supplied PS1 C730.0/730.2, not bundled."""
from PIL import Image
import numpy as np
from pathlib import Path
import sys
src=Path(sys.argv[1]);roots=[Path(p) for p in sys.argv[2:]]
def measure(path,boxes):
 a=np.array(Image.open(path).convert('RGB')).astype(int);ms=[]
 for x0,y0,x1,y1 in boxes:
  q=a[y0:y1,x0:x1,:];r,g,b=q.transpose(2,0,1);m=(g>r+12)&(g>b+10)&(g>52)
  y,x=np.where(m);assert len(x)>0;ms.append((float(x.mean()+x0),float(y.mean()+y0),x.max()-x.min()+1,y.max()-y.min()+1,len(x)))
 d=np.linalg.norm(np.array(ms[0][:2])-ms[1][:2])
 return float(d/((ms[0][3]+ms[1][3])/2)),float(min(ms[0][2],ms[1][2])/max(ms[0][2],ms[1][2]))
cases=[
 ('c730.0.png',((669,351,696,393),(700,344,719,393)),17,((145,92,159,113),(171,90,181,111))),
 ('c730.2.png',((650,363,682,403),(688,353,711,400)),18,((147,94,164,113),(175,92,181,109)))]
errs=[0.0]*len(roots)
for file,sbox,ang,nbox in cases:
 t,wr=measure(src/file,sbox);print(file,f'source spacing {t:.3f}, green-width ratio {wr:.3f}')
 sample_errors=[]
 for i,root in enumerate(roots):
  u,w=measure(root/f'build/eye-v284-phase-exe/build/lid-{ang:02}-106.ppm',nbox);err=abs(t-u);errs[i]+=err;sample_errors.append(err)
  print(f'variant {i} native angle {ang}: spacing {u:.3f}, width ratio {w:.3f}, local absolute spacing difference {err:.3f}')
 assert sample_errors[-1]<sample_errors[0]
print('sum of two local absolute spacing differences',','.join(f'{x:.3f}' for x in errs))
assert errs[-1]<errs[0]
print('PASS selected variant improves both sampled spacing comparisons; source/camera angle differences remain.')

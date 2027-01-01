#!/usr/bin/env python3
"""Actual late ring coverage and selected source color observations."""
from pathlib import Path
import numpy as np
from PIL import Image
import sys,subprocess,io
old,new,om,nm=map(Path,sys.argv[1:5]);src=sys.argv[5]
paths=[p/'build/firering-v222-exe/build' for p in (old,new,om,nm)]
def get(p):return np.array(Image.open(p).convert('RGB')).astype(int)
def mask(z):return (z[:,:,0]>200)&(z[:,:,2]>200)&(z[:,:,1]<80)
samples=[]
for t,box in [(1230,(650,440,950,690)),(1255,(300,400,650,680))]:
 raw=subprocess.run(['ffmpeg','-loglevel','error','-ss',str(t),'-i',src,'-frames:v','1','-f','image2pipe','-vcodec','png','-'],capture_output=True,check=True)
 im=Image.open(io.BytesIO(raw.stdout)).convert('RGB');assert im.size==(1280,720)
 x=np.array(im.crop(box)).astype(int)
 samples.append((t,np.percentile(x.reshape(-1,3),[25,50,75],axis=0).ravel()))
for name in ['firecorridor-late-rings.ppm','firecorridor-late-orbit-0-3.ppm','firecorridor-late-orbit-1-3.ppm','firecorridor-final-ring-return.ppm']:
 a,b,c,d=[get(p/name) for p in paths];u,v=mask(c),mask(d)
 assert v.sum()>u.sum()
 print(name,'actual visible wood-ring pixels',u.sum(),'->',v.sum(),f'({v.sum()/u.sum():.3f}x)')
 for t,w in samples:
  p=np.percentile(a[u],[25,50,75],axis=0).ravel();q=np.percentile(b[v],[25,50,75],axis=0).ravel()
  print(f'  C{t} local percentile L1 {abs(w-p).sum():.0f} -> {abs(w-q).sum():.0f}')
print('PASS selected actual ring coverage increases. Color comparisons are mixed across viewpoints, not a global fidelity score.')

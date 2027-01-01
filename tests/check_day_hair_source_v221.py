#!/usr/bin/env python3
"""Selected early daytime normal-form hair color comparisons; C730 held out."""
from pathlib import Path
from PIL import Image
import numpy as np
import sys,subprocess,io
old,new,mark=map(Path,sys.argv[1:4]);src=sys.argv[4]
paths=[p/'build/dayhair-short-exe/build' for p in (old,new,mark)]
def get(p):return np.array(Image.open(p).convert('RGB')).astype(int)
def mask(z):return (z[:,:,0]>200)&(z[:,:,2]>200)&(z[:,:,1]<80)
def feat(x):return np.percentile(x,[25,50,75],axis=0).ravel()
def red(x):
 r,g,b=x[...,0],x[...,1],x[...,2];return (r>55)&(r>1.5*g)&(r>2.25*b)&(g<165)
for t,box,angles in [(590.5,(550,340,705,451),[0,1,7]),(591,(600,310,735,395),[0,1,7]),(730,(590,280,730,379),[3,4,5])]:
 raw=subprocess.run(['ffmpeg','-loglevel','error','-ss',str(t),'-i',src,'-frames:v','1','-f','image2pipe','-vcodec','png','-'],capture_output=True,check=True)
 im=Image.open(io.BytesIO(raw.stdout)).convert('RGB');assert im.size==(1280,720)
 x=np.array(im.crop(box)).astype(int);f=feat(x[red(x)])
 for j in angles:
  k=f'hair-orbit-{j:03}.ppm';a,b,z=[get(p/k) for p in paths];m=mask(z)
  u,v=feat(a[m]),feat(b[m]);o,n=abs(f-u).sum(),abs(f-v).sum()
  assert n<o,(t,j,o,n)
  diff=np.any(a!=b,2);assert not (diff&~m).any()
  print(f'C{t} local orbit {j}: RGB percentile L1 {o:.0f} -> {n:.0f}, {diff.sum()} changed pixels only within actual hair texture support')
print('PASS nine selected local color comparisons improve, C730 held out; not a global fidelity score or exact light rig.')

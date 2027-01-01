#!/usr/bin/env python3
"""Local independent color and width comparison against supplied video C; C732 held out."""
from pathlib import Path
from PIL import Image
import numpy as np
import sys,subprocess,io
old,new,om,nm=map(Path,sys.argv[1:5]);src=sys.argv[5]
paths=[p/'build/creature-body-close-exe/build' for p in (old,new,om,nm)]
def get(p):return np.array(Image.open(p).convert('RGB')).astype(int)
def blue(x):return (x[...,2]>45)&(x[...,2]>x[...,0]*1.3)&(x[...,2]>x[...,1]*1.1)&(x[...,1]>x[...,0]*1.25)
def marker(x):return (x[...,0]>200)&(x[...,2]>200)&(x[...,1]<80)
def feat(x):return np.percentile(x,[25,50,75],axis=0).ravel()
def width(m):return max(np.ptp(np.where(r)[0])+1 if r.any() else 0 for r in m)
for t,bbox in [(590.5,(393,215,477,298)),(591,(494,325,570,354)),(732,(780,543,930,636))]:
 raw=subprocess.run(['ffmpeg','-loglevel','error','-ss',str(t),'-i',src,'-frames:v','1','-f','image2pipe','-vcodec','png','-'],capture_output=True,check=True)
 im=Image.open(io.BytesIO(raw.stdout)).convert('RGB');assert im.size==(1280,720)
 x=np.array(im.crop(bbox)).astype(int);f=feat(x[blue(x)])
 for name in ['creature-orbit-awake-032.ppm','creature-orbit-awake-080.ppm','creature-orbit-awake-096.ppm']:
  a,b=get(paths[0]/name),get(paths[1]/name);u,v=marker(get(paths[2]/name))&blue(a),marker(get(paths[3]/name))&blue(b)
  o,n=sum(abs(f-feat(a[u]))),sum(abs(f-feat(b[v])))
  assert n<o and width(v)>width(u)
  print(f'C{t} {name}: local percentile L1 {o:.0f} -> {n:.0f}; blue body max row span {width(u)} -> {width(v)} native pixels')
print('PASS nine local color comparisons improve, including held-out C732; wider blue bell visible in three actual close views. Not a global fidelity score or species identification.')

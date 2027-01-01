#!/usr/bin/env python3
"""Local independent color comparison against supplied video C; C732 held out."""
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np
import sys,subprocess,io
old,new,om,nm=map(Path,sys.argv[1:5]);src=sys.argv[5]
paths=[p/'build/creature-cap-orbit-exe/build' for p in (old,new,om,nm)]
def get(p):return np.array(Image.open(p).convert('RGB')).astype('int16')
def mask(p):z=get(p);return (z[:,:,0]>200)&(z[:,:,2]>200)&(z[:,:,1]<80)
def features(x):return np.percentile(x,[25,50,75],axis=0).ravel(),np.mean((x[:,2]>x[:,0]*1.3)&(x[:,1]>x[:,0]*1.3))
for t,poly in [(590.5,[(397,207),(411,199),(438,198),(451,211),(449,215),(397,215)]),(591,[(498,321),(512,306),(533,293),(545,293),(550,317),(543,325),(501,324)]),(732,[(799,511),(818,470),(884,473),(934,516),(871,546),(824,534)])]:
 raw=subprocess.run(['ffmpeg','-loglevel','error','-ss',str(t),'-i',src,'-frames:v','1','-f','image2pipe','-vcodec','png','-'],capture_output=True,check=True)
 im=Image.open(io.BytesIO(raw.stdout)).convert('RGB');assert im.size==(1280,720)
 ms=Image.new('L',im.size);ImageDraw.Draw(ms).polygon(poly,fill=1)
 x=np.array(im).astype('int16')[np.array(ms)>0];x=x[(x[:,2]>1.1*x[:,1])&(x[:,2]>1.05*x[:,0])]
 f,u=features(x)
 for name in ['creature-orbit-awake-032.ppm','creature-orbit-awake-080.ppm','creature-orbit-idle-080.ppm']:
  a=get(paths[0]/name)[mask(paths[2]/name)];b=get(paths[1]/name)[mask(paths[3]/name)]
  v,w=features(a),features(b);o,n=sum(abs(f-v[0])),sum(abs(f-w[0]))
  assert n<o and abs(w[1]-u)<abs(v[1]-u)
  print(f'C{t} {name}: local percentile L1 {o:.0f} -> {n:.0f}, blue accent share {v[1]:.3f} -> {w[1]:.3f}, source {u:.3f}')
print('PASS nine local color comparisons improve, including held-out C732; not a global fidelity score or species identification')

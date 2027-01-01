#!/usr/bin/env python3
"""Compare color percentiles in matching red resting or magenta pulsed patches."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image
A,B,S=map(Path,sys.argv[1:4]);A=A/'build/full-clearance-exe/build';B=B/'build/full-v215-exe/build'
src={}
for t,box in [(725,(545,268,820,526)),(730,(250,455,506,600))]:
 a=np.asarray(Image.open(S/f'C{t}.png').convert('RGB'));x,y,x2,y2=box;v=a[y:y2,x:x2,:3].reshape(-1,3)
 m=(v[:,0]>v[:,1].astype(int)+30)&(v[:,0]>50)&(v[:,0]>v[:,2].astype(int)*.7);src[t]=v[m]
for f in ['day-cliff-approach.ppm','day-cliff-cap1.ppm','day-cliff-cap2.ppm','day-cliff-cap3.ppm']:
 x=np.asarray(Image.open(A/f));y=np.asarray(Image.open(B/f));mask=np.any(x!=y,2)
 for t,s in src.items():
  if t==725:
   if f=='day-cliff-approach.ppm':continue # no active pulse on approach
   m=mask&(x[:,:,2].astype(int)>x[:,:,0].astype(int)+10)&(x[:,:,0]>50)
  else:m=mask&(x[:,:,0].astype(int)>x[:,:,2].astype(int)+30)&(x[:,:,0]>50)
  assert m.sum()>=25
  def score(p):return round(float(np.abs(np.percentile(p[m],[25,50,75],axis=0)-np.percentile(s,[25,50,75],axis=0)).sum()),1)
  a,b=score(x),score(y);assert b<a
  print(f'C{t} {f}: matching local hue percentile L1 distance {a} -> {b}')
print('PASS all seven matching local color comparisons improve, NOT a global fidelity score')

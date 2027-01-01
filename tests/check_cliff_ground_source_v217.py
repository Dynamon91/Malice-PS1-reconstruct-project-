#!/usr/bin/env python3
"""Local color-balance audit for two visually documented soil patches."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image
A,B,S=map(Path,sys.argv[1:4]);A=A/'build/full-v216-exe/build';B=B/'build/full-v217-exe/build'
S=np.asarray(Image.open(S/'C725.png').convert('RGB')).astype(int);src={}
for label,box in [('warm',(410,310,545,433)),('cool',(820,292,906,416))]:
 x,y,x2,y2=box;a=S[y:y2,x:x2].reshape(-1,3)
 if label=='warm':m=(a[:,0]>60)&(a[:,1]>75)&(a[:,2]<a[:,0]*.7)&(a[:,0]>a[:,1]*.55)
 else:m=(a[:,1]>50)&(a[:,2]>35)&(a[:,1]>a[:,2]*.8)&(a[:,0]<a[:,1]*.8)
 src[label]=a[m]
for f in ['day-cliff-approach.ppm','day-cliff-cap1.ppm','day-cliff-cap2.ppm']:
 u=np.asarray(Image.open(A/f).convert('RGB')).astype(int);v=np.asarray(Image.open(B/f).convert('RGB')).astype(int);d=np.any(u!=v,2)
 for lab,s in src.items():
  if lab=='warm':m=d&(v[:,:,0]>55)&(v[:,:,1]>65)&(v[:,:,2]<v[:,:,0]*.7)&(v[:,:,0]>v[:,:,1]*.55)
  else:m=d&(v[:,:,1]>40)&(v[:,:,2]>32)&(v[:,:,1]>v[:,:,2]*.8)&(v[:,:,0]<v[:,:,1]*.8)&(v[:,:,2]>v[:,:,0])
  assert m.sum()>=25
  score=lambda a:round(float(np.abs(np.percentile(a[m],[25,50,75],axis=0)-np.percentile(s,[25,50,75],axis=0)).sum()),1)
  a,b=score(u),score(v);assert b<a
  print(f'C725 {lab} {f}: matching local hue percentile L1 distance {a} -> {b}')
print('PASS all six matched local color comparisons improve, NOT a global fidelity score')

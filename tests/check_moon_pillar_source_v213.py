#!/usr/bin/env python3
"""Local color-balance audit of user-supplied reference crops; no source pixels bundled."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image
A,B,S=map(Path,sys.argv[1:4])
A=A/'build/moonhazard-pace-exe/build';B=B/'build/moonhazard-pace-exe/build'
src=[]
for t,box in [(1626,(710,12,855,205)),(1627,(995,110,1105,400))]:
 im=np.asarray(Image.open(S/f'C{t}.png').convert('RGB'));x,y,x2,y2=box;p=im[y:y2,x:x2].reshape(-1,3);p=p[p.max(1)>12];src.append((t,p))
for f in ['hazard-sweep-safe-000.ppm','hazard-orbit-016.ppm','hazard-orbit-096.ppm','hazard-contact-004.ppm']:
 x=np.asarray(Image.open(A/f));y=np.asarray(Image.open(B/f));mask=np.any(x!=y,2)
 for t,s in src:
  def score(p):
   q=p[mask];q=q[q.max(1)>12];return round(float(np.abs(np.percentile(q,[25,50,75],axis=0)-np.percentile(s,[25,50,75],axis=0)).sum()),1)
  a,b=score(x),score(y);assert b<a
  print(f'C{t} {f}: local percentile L1 distance {a} -> {b}')
print('PASS all eight local color comparisons improve, NOT a global fidelity score')

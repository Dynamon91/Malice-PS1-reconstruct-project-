#!/usr/bin/env python3
"""Local color-balance audit; source PNG crops are user-provided frames, not bundled."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
A,B,S=map(Path,sys.argv[1:4])
A=A/'build';B=B/'build'
src=[]
for t,box in [(1630,(920,90,1105,300)),(1631,(785,80,965,345))]:
    im=np.asarray(Image.open(S/f'C{t}.png').convert('RGB'));x,y,x2,y2=box
    a=im[y:y2,x:x2].reshape(-1,3)
    a=a[a.max(1)>12];src.append((t,a))
for mode,p in [('moonhazard-pace-exe','hazard-sweep-safe-000.ppm'),('moonhazard-pace-exe','hazard-orbit-096.ppm'),('moonhazardclose-pace-exe','hazard-orbit-000.ppm'),('full-exe','moon-final-sweep.ppm')]:
    x=np.asarray(Image.open(A/mode/'build'/p));y=np.asarray(Image.open(B/mode/'build'/p));mask=np.any(x!=y,2)
    a=x[mask];b=y[mask];a=a[a.max(1)>12];b=b[b.max(1)>12]
    for t,s in src:
        score=lambda z:round(float(np.abs(np.percentile(z,[25,50,75],axis=0)-np.percentile(s,[25,50,75],axis=0)).sum()),1)
        u,v=score(a),score(b);assert v<u
        print(f'{mode}/{p} C{t}: local percentile L1 distance {u} -> {v}')
print('PASS all eight local color comparisons improve; NOT a global fidelity score')

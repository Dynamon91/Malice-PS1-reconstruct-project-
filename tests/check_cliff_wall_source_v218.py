#!/usr/bin/env python3
"""Local color-balance audit for the source-lit high blue wall near the caps."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image
A,B,S=map(Path,sys.argv[1:4]);A=A/'build/full-v217-exe/build';B=B/'build/full-v219-exe/build'
def blue(v):
 return (v[...,2]>v[...,0]+15)&(v[...,2]>v[...,1]+8)&(v[...,2]>15)&(v[...,0]<35)
S=np.asarray(Image.open(S/'C725.png').convert('RGB')).astype(int);v=S[300:495,1000:1105].reshape(-1,3)
tar=np.percentile(v[blue(v)],[25,50,75],axis=0)
for f in ['day-cliff-approach.ppm','day-cliff-cap1.ppm','day-cliff-cap2.ppm','day-cliff-cap3.ppm']:
 u=np.asarray(Image.open(A/f).convert('RGB')).astype(int);w=np.asarray(Image.open(B/f).convert('RGB')).astype(int);d=np.any(u!=w,2)
 m=d&blue(u)&blue(w)
 assert m.sum()>100
 def score(x):return round(float(np.abs(np.percentile(x[m],[25,50,75],axis=0)-tar).sum()),1)
 a,b=score(u),score(w);assert b<a
 print(f'C725 {f}: matching local blue wall percentile L1 distance {a} -> {b}')
print('PASS four local color comparisons improve, NOT a global fidelity score')

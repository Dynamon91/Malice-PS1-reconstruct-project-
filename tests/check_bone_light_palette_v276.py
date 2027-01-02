from PIL import Image
from pathlib import Path
import numpy as np,sys
S,B,C,M=map(Path,sys.argv[1:])
a=np.array(Image.open(S).convert('RGB'))[445:671,575:754];r,g,b=a.transpose(2,0,1).astype(int);m=(r>35)&(g>50)&(r+g>b*1.7)&(b<190);A=a[m]
def dist(a,b):return float(np.abs(np.quantile(a,[.25,.5,.75],axis=0)-np.quantile(b,[.25,.5,.75],axis=0)).sum())
for tag in ['skull-bone-1-096','skull-bone-1-112','skull-bone-1-128']:
 a,b,m=[np.array(Image.open(p/(tag+'.ppm')).convert('RGB')) for p in (B,C,M)]
 r,g,k=m.transpose(2,0,1).astype(int);mask=(r>220)&(g<20)&(k>220)&np.any(b!=m,axis=2)
 x,y=a[mask],b[mask];p,q=dist(A,x),dist(A,y);print(tag,len(A),len(x),p,q,np.median(A,axis=0),np.median(x,axis=0),np.median(y,axis=0));assert q<p
print('PASS three local source palette comparisons improve; unmatched source camera, no global fidelity metric')

from PIL import Image
from pathlib import Path
import numpy as np,sys
S,B,C,M=map(Path,sys.argv[1:])
def src(t,roi):
 a=np.array(Image.open(S/f'{t}.png').convert('RGB'));x,y,x2,y2=roi;a=a[y:y2,x:x2];r,g,b=a.transpose(2,0,1).astype(int);m=(g>r*1.6)&(g>b*1.25)&(g>20)&(r<80);return a[m]
def dist(a,b):return float(np.abs(np.quantile(a,[.25,.5,.75],axis=0)-np.quantile(b,[.25,.5,.75],axis=0)).sum())
for t,sr,tag in [(710,(240,260,480,455),'bank-076'),(712,(760,410,905,650),'bank-088'),(712,(245,415,395,560),'bank-096')]:
 a,b,m=[np.array(Image.open(p/(tag+'.ppm')).convert('RGB')) for p in (B,C,M)]
 r,g,k=m.transpose(2,0,1).astype(int);mask=(r>220)&(g<20)&(k>220)&np.any(b!=m,axis=2)
 A=src(t,sr);x,y=a[mask],b[mask];p,q=dist(A,x),dist(A,y);print(t,tag,len(A),len(x),p,q,np.median(A,axis=0),np.median(x,axis=0),np.median(y,axis=0));assert q<p
print('PASS 3 approximate local leaf palette comparisons; unmatched camera and no global accuracy claim')

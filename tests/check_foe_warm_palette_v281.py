from PIL import Image
from pathlib import Path
import numpy as np,sys
S,B,C,M=map(Path,sys.argv[1:])
def src(t,roi):
 a=np.array(Image.open(S/f'{t}.png').convert('RGB'));x,y,x2,y2=roi;a=a[y:y2,x:x2];r,g,b=a.transpose(2,0,1).astype(int);m=(r>g*1.25)&(g>b*1.2)&(r>50);return a[m]
def dist(a,b):return float(np.abs(np.quantile(a,[.25,.5,.75],axis=0)-np.quantile(b,[.25,.5,.75],axis=0)).sum())
for t,sr,tag in [('718.00',(800,210,965,355),'foeturn-1-024'),('718.25',(840,195,960,322),'foeturn-1-032'),('718.50',(795,180,943,300),'foeturn-1-040')]:
 a,b,m=[np.array(Image.open(p/(tag+'.ppm')).convert('RGB')) for p in (B,C,M)]
 r,g,k=m.transpose(2,0,1).astype(int);mask=(r>g+8)&(k>g+8)&(r>20)&(k>20)&np.any(b!=m,axis=2)
 A=src(t,sr);x,y=a[mask],b[mask];p,q=dist(A,x),dist(A,y);print(t,tag,len(A),len(x),p,q,np.median(A,axis=0),np.median(x,axis=0),np.median(y,axis=0));assert q<p
print('PASS three approximate local warm material palette comparisons; unmatched camera and material/light cause not established')

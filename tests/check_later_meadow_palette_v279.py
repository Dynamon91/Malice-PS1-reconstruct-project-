from PIL import Image
from pathlib import Path
import numpy as np,sys
S,B,C=map(Path,sys.argv[1:])
def colors(p,roi):
 a=np.array(Image.open(p).convert('RGB'));x,y,x2,y2=roi;a=a[y:y2,x:x2];r,g,b=a.transpose(2,0,1).astype(int);m=(g>r*.85)&(g>b*1.25)&(g>12)&(r<200);return a[m]
def dist(a,b):return float(np.abs(np.quantile(a,[.25,.5,.75],axis=0)-np.quantile(b,[.25,.5,.75],axis=0)).sum())
pairs=[]
for t,sr,tag,nr in [(710,(932,298,1070,365),'bank-096',(115,156,141,175)),(712,(260,540,500,680),'bank-088',(111,145,143,171)),(712,(537,544,674,640),'bank-096',(167,162,200,186)),(718,(300,325,480,455),'bank-088',(173,143,201,158))]:
 a=colors(S/f'{t}.png',sr);b=colors(B/(tag+'.ppm'),nr);c=colors(C/(tag+'.ppm'),nr)
 if min(len(a),len(b),len(c))<20:raise ValueError((t,len(a),len(b),len(c)))
 p,q=dist(a,b),dist(a,c);pairs.append((p,q));print(t,tag,len(a),len(b),len(c),p,q,np.median(a,axis=0),np.median(b,axis=0),np.median(c,axis=0))
assert sum(q<p for p,q in pairs)>=3
print('PASS approximate source local meadow palette; cameras not matched and no global fidelity metric')

from PIL import Image
import numpy as np
from pathlib import Path
import sys
S,B,C=map(Path,sys.argv[1:])
def eye(p,roi,xmin=0.15,xmax=.85):
 a=np.array(Image.open(p).convert('RGB'));x,y,h,k=roi;a=a[y:k,x:h];m=a.max(axis=2)<30;n=m.shape[1];xx=[];yy=[]
 for i in range(int(n*xmin),int(n*xmax)):
  v=np.flatnonzero(m[:,i])
  if len(v)>3:xx.append(i);yy.append(v[0])
 return float(np.polyfit(xx,yy,1)[0]),int(np.sum(m)),int(np.ptp(np.where(m)[1])+1),int(np.ptp(np.where(m)[0])+1)
ref=[eye(S/'696.png',(340,45,529,160)),eye(S/'696.png',(570,0,785,170))]
old=[eye(B/'day-bone-approach.ppm',box) for box in [(88,37,142,99),(151,37,207,99)]]
new=[eye(C/'day-bone-approach.ppm',box) for box in [(88,37,142,99),(151,37,207,99)]]
print('upper socket slopes and area/width/height in approximate local unmatched crops',ref,old,new)
print('absolute combined slope error',sum(abs(a[0]-b[0]) for a,b in zip(ref,old)),sum(abs(a[0]-b[0]) for a,b in zip(ref,new)))
def colors(p,roi):
 a=np.array(Image.open(p).convert('RGB'));x,y,x2,y2=roi;a=a[y:y2,x:x2];r,g,b=a.transpose(2,0,1).astype(int);m=(b>g*.95)&(g>r*1.35)&(g>25)&(b<190);return a[m]
def dist(a,b):return float(np.abs(np.quantile(a,[.25,.5,.75],axis=0)-np.quantile(b,[.25,.5,.75],axis=0)).sum())
pairs=[]
for t,sr,tag,nr in [(698,(380,10,530,105),'day-skull-approach',(85,10,155,59)),(700,(182,370,330,530),'day-skull-eye',(90,140,130,165)),(704,(450,180,780,340),'day-skull-eye',(90,0,175,40)),(696,(470,145,535,190),'day-bone-approach',(108,88,133,111))]:
 a=colors(S/f'{t}.png',sr);b=colors(B/(tag+'.ppm'),nr);c=colors(C/(tag+'.ppm'),nr);p,q=dist(a,b),dist(a,c);pairs.append((p,q));print(t,tag,len(a),len(b),len(c),p,q,np.median(a,axis=0),np.median(b,axis=0),np.median(c,axis=0))
assert sum(q<p for p,q in pairs)>=3
assert sum(abs(a[0]-b[0]) for a,b in zip(ref,new))<sum(abs(a[0]-b[0]) for a,b in zip(ref,old))
print('PASS local direction and palette; different source camera/lighting, no exact dimensions or global accuracy claim')

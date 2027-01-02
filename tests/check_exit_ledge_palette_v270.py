"""Approximate local source grass colour vs newly exposed exit floor."""
from pathlib import Path
from PIL import Image
import numpy as np,sys
source,b,c,mo,mn=map(Path,sys.argv[1:])
def masks(a):
 r,g,b=a.transpose(2,0,1);hi=lambda x:x>=235;lo=lambda x:x<10
 return [(hi(r)&lo(g)&hi(b)),(hi(r)&lo(g)&lo(b)),(hi(r)&hi(g)&lo(b)),(lo(r)&hi(g)&hi(b)),(hi(r)&(g>=115)&(g<=145)&lo(b))]
def src(t,roi):
 a=np.array(Image.open(source/f'{t}.png').convert('RGB'));x,y,x2,y2=roi;a=a[y:y2,x:x2];r,g,b=a.transpose(2,0,1).astype(int);m=(g>r*1.3)&(g>b*1.15)&(g>=16)&(g<120);return a[m]
def dist(a,b):return float(np.abs(np.quantile(a,[.25,.5,.75],axis=0)-np.quantile(b,[.25,.5,.75],axis=0)).sum())
for t,roi,tag in [(770,(35,225,370,350),'day-exit-ledge'),(770,(35,225,370,350),'birdhead-exit-0-020'),(772,(0,299,450,359),'day-exit-approach'),(772,(0,299,450,359),'birdhead-exit-1-112')]:
 a=src(t,roi);f=tag+'.ppm';aa,zz,uu,vv=[np.array(Image.open(d/f))for d in (b,c,mo,mn)]
 om=[m&~o for m,o in zip(masks(uu),masks(aa))];nm=[m&~o for m,o in zip(masks(vv),masks(zz))];rev=nm[0]&np.logical_or.reduce(om[1:]);x,y=aa[rev],zz[rev]
 p,q=dist(a,x),dist(a,y);assert q<p;print(t,tag,len(a),len(x),round(p,1),round(q,1),np.median(a,axis=0),np.median(y,axis=0))
print('PASS 4/4 approximate local palette comparisons improve; not global fidelity')

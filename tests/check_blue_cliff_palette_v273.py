from pathlib import Path
from PIL import Image
import numpy as np,sys
S,B,C=map(Path,sys.argv[1:])
def crop(p,roi):
 a=np.array(Image.open(p).convert('RGB'));x,y,x2,y2=roi;a=a[y:y2,x:x2];r,g,b=a.transpose(2,0,1).astype(int);m=(b>g*1.25)&(b>r*1.5)&(b>8)&(b<140);return a[m]
def dist(a,b):return float(np.abs(np.quantile(a,[.25,.5,.75],axis=0)-np.quantile(b,[.25,.5,.75],axis=0)).sum())
pairs=[]
for t,sr,tag,nr in [(770,(330,90,475,235),'day-exit-approach',(238,40,310,175)),(772,(330,50,475,240),'day-exit-approach',(8,50,80,170)),(757,(8,80,92,190),'day-bird-standing',(5,55,110,175)),(759,(142,6,237,85),'day-cliff-terrace',(0,45,95,160))]:
 a=crop(S/f'{t}.png',sr);b=crop(B/(tag+'.ppm'),nr);c=crop(C/(tag+'.ppm'),nr)
 p,q=dist(a,b),dist(a,c);pairs.append((p,q));print(t,tag,len(a),len(b),len(c),p,q,np.median(a,axis=0),np.median(b,axis=0),np.median(c,axis=0))
assert sum(q<p for p,q in pairs)==3
print('PASS approximate local palette 3/4 crops improve; no global fidelity metric')

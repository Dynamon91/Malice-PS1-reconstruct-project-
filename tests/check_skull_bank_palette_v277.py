from PIL import Image
from pathlib import Path
import numpy as np,sys
S,B,C=map(Path,sys.argv[1:])
def colors(p,roi):
 a=np.array(Image.open(p).convert('RGB'));x,y,x2,y2=roi;a=a[y:y2,x:x2];r,g,b=a.transpose(2,0,1).astype(int);m=(g>r*.85)&(g>b*.9)&(g>12)&(r<230);return a[m]
def dist(a,b):return float(np.abs(np.quantile(a,[.25,.5,.75],axis=0)-np.quantile(b,[.25,.5,.75],axis=0)).sum())
pairs=[]
for t,sr,tag,nr in [(698,(858,137,1090,182),'bank-036',(176,132,215,190)),(700,(874,234,1070,365),'bank-052',(184,134,216,185)),(708,(470,425,890,613),'bank-072',(131,175,177,221)),(708,(375,385,470,545),'bank-052',(92,149,130,191))]:
 a=colors(S/f'{t}.png',sr);b=colors(B/(tag+'.ppm'),nr);c=colors(C/(tag+'.ppm'),nr);p,q=dist(a,b),dist(a,c);pairs.append((p,q));print(t,tag,len(a),len(b),len(c),p,q,np.median(a,axis=0),np.median(b,axis=0),np.median(c,axis=0))
assert sum(q<p for p,q in pairs)>=3
print('PASS approximate source local material palette, not matched source camera or global accuracy')

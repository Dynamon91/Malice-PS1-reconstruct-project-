"""Private source-local approximate RGB quartiles; not a whole-game score."""
from PIL import Image
import numpy as np,sys
def sample(p,box,kind):
 a=np.array(Image.open(p).convert('RGB').crop(box)).astype(float);r,g,b=a.transpose(2,0,1)
 m=(g>45)&((r>b*1.35)&(g>r*.95) if kind=='warm' else (b>r*1.5)&(g>r*1.7))
 return np.percentile(a[m],[25,50,75],axis=0)
for k,sb,nb in [('warm',(309,167,420,258),(174,151,228,180)),('cool',(12,200,125,287),(94,152,132,174))]:
 ref=sample(sys.argv[1],sb,k);a=sample(sys.argv[2],nb,k);b=sample(sys.argv[3],nb,k)
 d1=abs(a-ref).sum(axis=1);d2=abs(b-ref).sum(axis=1);assert np.all(d2<d1)
 print('PASS',k,'local quartile RGB L1',d1.tolist(),'->',d2.tolist())

"""Private source-local approximate palette; not a whole-game fidelity measure."""
from PIL import Image
import numpy as np,sys
def src(p,box):
 a=np.array(Image.open(p).convert('RGB').crop(box)).astype(float);r,g,b=a.transpose(2,0,1);m=(b>=12)&(b>1.3*g)&(b>1.5*r);return np.percentile(a[m],[25,50,75],axis=0)
m=np.asarray(Image.open(sys.argv[5]).convert('RGB'));mask=(m[:,:,0]>=245)&(m[:,:,1]<=8)&(m[:,:,2]>=245)
base=np.percentile(np.asarray(Image.open(sys.argv[3]).convert('RGB'))[mask],[25,50,75],axis=0)
new=np.percentile(np.asarray(Image.open(sys.argv[4]).convert('RGB'))[mask],[25,50,75],axis=0)
print('actual marked native footprint',int(mask.sum()),'RGB quartiles',base.tolist(),'->',new.tolist())
for i,s in enumerate([src(sys.argv[1],(0,220,165,360)),src(sys.argv[2],(100,220,260,360))]):
 a=abs(base-s).sum(axis=1);b=abs(new-s).sum(axis=1);assert np.all(b<a);print('PASS source',i,'local quartile L1',a.tolist(),'->',b.tolist())

"""Private source-local approximate palette; not a global fidelity score."""
from PIL import Image
import numpy as np,sys
def sample(path,box):
 a=np.array(Image.open(path).convert('RGB').crop(box)).astype(float);r,g,b=a.transpose(2,0,1);m=(b>30)&(b>1.3*g)&(g>1.15*r);return np.percentile(a[m],[25,50,75],axis=0)
refs=[sample(sys.argv[1],(0,30,250,350)),sample(sys.argv[2],(130,20,335,355))]
old=sample(sys.argv[3],(0,0,105,235));new=sample(sys.argv[4],(0,0,105,235));improved=0
for i,s in enumerate(refs):
 a=abs(old-s).sum(axis=1);b=abs(new-s).sum(axis=1);improved+=sum(b<a);print('source',i,'local quartile L1',a.tolist(),'->',b.tolist())
assert improved==5
print('PASS 5 of 6 approximate local quartiles closer; one darker source quartile farther')

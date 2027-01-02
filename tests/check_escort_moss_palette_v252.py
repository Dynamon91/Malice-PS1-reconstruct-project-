"""Private-reference local palette check, not a global fidelity score.
Inputs: C1314.png C1314.5.png base-root.ppm candidate-root.ppm.
The supplied footage is not distributed with this code.
"""
from PIL import Image
import numpy as np,sys
def sample(path,box):
 a=np.array(Image.open(path).convert('RGB').crop(box)).astype(float)
 r,g,b=a.transpose(2,0,1);m=(g>25)&(g>r*1.6)&(g>b*1.65)
 return np.percentile(a[m],[25,50,75],axis=0)
refs=[sample(sys.argv[1],(210,0,320,115)),sample(sys.argv[2],(40,0,160,100))]
box=(0,0,145,128);old=sample(sys.argv[3],box);new=sample(sys.argv[4],box)
for i,s in enumerate(refs):
 a=abs(s-old).sum(axis=1);b=abs(s-new).sum(axis=1)
 print(f'PASS local green cap quartile L1 distance source {i}: {a.tolist()} -> {b.tolist()}')
 assert np.all(b<a)

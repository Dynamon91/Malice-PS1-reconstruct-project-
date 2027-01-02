from PIL import Image
import numpy as np
from pathlib import Path
import sys
S,B,C=map(Path,sys.argv[1:])
src=Image.open(S).convert('RGB').crop((175,0,1111,720)).resize((320,240),Image.Resampling.BOX)
B=Image.open(B).convert('RGB');C=Image.open(C).convert('RGB')
dims=[]
for name,a in [('source',src),('old',B),('new',C)]:
 a=np.array(a)[155:190,20:318];r,g,b=a.transpose(2,0,1).astype(int);m=(r>105)&(g>120)&(b>135)&(r>g*.60)&(b>g*.9)
 y,x=np.where(m);w,h=int(np.ptp(x))+1,int(np.ptp(y))+1;dims.append((w,h));print(name,len(x),int(x.min()+20),int(x.max()+20),int(y.min()+155),int(y.max()+155),w,h)
assert sum(abs(a-b) for a,b in zip(dims[0],dims[2]))<sum(abs(a-b) for a,b in zip(dims[0],dims[1]))
print('PASS approximate visible glyph width and height closer; unmatched source lighting and camera')

"""Rendered higher compact hair crown and narrow gold ties (v0.47)."""
from pathlib import Path
from PIL import Image
import numpy as np
root=Path(__file__).resolve().parents[1]
def rgb(view,box):
 return np.asarray(Image.open(root/f'build/day-model-{view}.ppm').convert('RGB').crop(box),dtype=np.int16)
def silhouette(view,box):
 a=rgb(view,box);r,g,b=a.transpose(2,0,1)
 m=(r>90)&(r>g*2.35)&(g>b+7)&(g<90)&(r-b>65)
 y,x=np.where(m)
 return int(np.ptp(x)+1),int(y.min()+box[1]),int(y.max()+box[1]),int(len(x))
w,t,b,n=silhouette('rear',(96,35,224,116))
assert 85<=w<=95 and 42<=t<=51 and b<=115 and n>=2950,(w,t,b,n)
print(f'PASS rear raised crown, compact lower tip: width={w}, top={t}, bottom={b}, red pixels={n}')
w,t,b,n=silhouette('front',(96,33,224,118))
assert 71<=w<=82 and 39<=t<=48 and 90<=b<=102,(w,t,b,n)
print(f'PASS frontal broader lock crowns: width={w}, top={t}, bottom={b}')
def gold(view,box):
 a=rgb(view,box);r,g,b=a.transpose(2,0,1)
 return (r>120)&(g>100)&(g<r*0.93)&(g>r*0.58)&(b<85)
m=gold('face-open',(123,40,198,84));left=m[:,:35].sum();right=m[:,35:].sum()
assert 15<=left<=85 and 15<=right<=85 and m.sum()<=130,(left,right)
print(f'PASS both narrow gold bindings: left={left}, right={right}')
m=gold('front-quarter',(129,42,197,86))
assert 35<=m.sum()<=120
print(f'PASS gold bindings retained at front quarter: {m.sum()} pixels')

"""Approximate local source band palette compared with real native texture markers."""
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np,sys
source,b,c,mo,mn=map(Path,sys.argv[1:])
samples=[('772 bottom',772,[(76,249),(194,249),(201,281),(82,284),(56,267)]),('772 right',772,[(285,61),(311,68),(307,216),(280,238),(272,223),(284,210)]),('770 right',770,[(296,0),(305,0),(319,43),(307,158),(296,171),(284,168),(299,150),(306,43)]),('770 bottom',770,[(230,129),(249,153),(277,171),(296,158),(298,168),(278,178),(252,169),(227,143)])]
def src(s):
 name,t,poly=s;a=np.array(Image.open(source/f'{t}.png').convert('RGB'));im=Image.new('L',(a.shape[1],a.shape[0]));ImageDraw.Draw(im).polygon(poly,fill=1);m=np.array(im).astype(bool);r,g,b=a.transpose(2,0,1).astype(int);m&=(r>55)&(r>g*1.1)&(g>b*1.1)
 return a[m]
def dist(a,b):return float(np.abs(np.quantile(a,[.25,.5,.75],axis=0)-np.quantile(b,[.25,.5,.75],axis=0)).sum())
mask=lambda a:(a[:,:,0]>=235)&(a[:,:,1]<10)&(a[:,:,2]>=235)
old=[];new=[]
for sm,tag in zip(samples,['day-exit-limit','day-exit-approach','birdhead-exit-1-112','birdhead-exit-0-020']):
 f=tag+'.ppm';aa,zz,uu,vv=[np.array(Image.open(j/f)) for j in (b,c,mo,mn)]
 ms=(mask(uu)&~mask(aa))|(mask(vv)&~mask(zz));a=src(sm);x,y=aa[ms],zz[ms];p,q=dist(a,x),dist(a,y);old.append(p);new.append(q)
 print(sm[0],tag,len(a),len(x),round(p,1),round(q,1),np.median(a,axis=0),np.median(x,axis=0),np.median(y,axis=0))
assert sum(new)<sum(old)
print('PASS aggregate local palette distance improves; individual comparisons stated, not exact camera matches or global fidelity',sum(x>y for x,y in zip(old,new)),'/4')

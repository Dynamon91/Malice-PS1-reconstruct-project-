"""Approximate local source/native colour quartiles, separately supplied source captures."""
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np,sys
source,b,c,mo,mn=map(Path,sys.argv[1:])
samples=[('745 left',745,[(123,19),(164,19),(179,30),(151,64),(136,81),(142,111),(160,129),(145,144),(124,110),(116,80)]),('745 right',745,[(248,2),(266,0),(278,54),(281,68),(267,102),(247,139),(240,132),(256,91),(263,67)]),('757 left',757,[(148,0),(188,0),(187,77),(197,150),(193,184),(176,182),(164,145),(160,82)]),('757 right',757,[(282,0),(309,0),(369,111),(372,130),(333,168),(285,188),(280,179),(325,144),(349,120)])]
def src(s):
 name,t,poly=s;a=np.array(Image.open(source/f'{t}.png').convert('RGB'));im=Image.new('L',(a.shape[1],a.shape[0]));ImageDraw.Draw(im).polygon(poly,fill=1);m=np.array(im).astype(bool)
 r,g,b=a[:,:,0].astype(int),a[:,:,1].astype(int),a[:,:,2].astype(int);m&=(r>100)&(g>55)&(r>g*0.9)&(b<g*0.75);return a[m]
def native(tag):
 f='birdhead-'+tag+'.ppm';aa,zz,oo,nn=[np.array(Image.open(d/f))for d in (b,c,mo,mn)]
 mask=lambda a:(a[:,:,0]>235)&(a[:,:,1]<10)&(a[:,:,2]>235)
 m=(mask(oo)&~mask(aa))|(mask(nn)&~mask(zz));return aa[m],zz[m]
def dist(a,b):return float(np.abs(np.quantile(a,[.25,.5,.75],axis=0)-np.quantile(b,[.25,.5,.75],axis=0)).sum())
old=[];new=[]
for sm,tag in zip(samples,['standing-1-001','standing-1-020','standing-1-096','standing-1-112']):
 a=src(sm);x,y=native(tag);p,q=dist(a,x),dist(a,y);old.append(p);new.append(q);print(sm[0],tag,len(a),len(x),round(p,1),round(q,1),np.median(a,axis=0),np.median(y,axis=0))
assert sum(y<x for x,y in zip(old,new))==3 and sum(new)<sum(old)
print('PASS 3/4 local palette comparisons improve; one remains worse. Not an exact camera match or game-wide fidelity score.')

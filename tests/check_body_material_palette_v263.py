"""Approximate local body colour samples from supplied C footage, not a global metric."""
from pathlib import Path
from PIL import Image,ImageDraw
from scipy.ndimage import label
import numpy as np,sys
refdir,base,cand,oldmark,newmark=map(Path,sys.argv[1:])
samples=[
 ('751',((230,225),(252,222),(268,242),(277,272),(264,299),(236,312),(208,306),(191,284),(199,260)),'standing-0-001'),
 ('753',((202,249),(238,246),(248,278),(248,322),(229,353),(183,354),(150,326),(151,299),(173,271)),'standing-0-020'),
 ('753',((373,237),(404,239),(423,269),(445,307),(428,322),(384,326),(345,317),(330,295),(346,261)),'standing-0-112'),
 ('759',((48,41),(94,21),(142,17),(185,40),(216,84),(218,139),(194,173),(122,186),(58,166),(39,116)),'standing-1-096'),
 ('759',((356,93),(410,70),(477,68),(477,164),(423,170),(371,158),(352,130)),'standing-1-112')]
q=lambda a:np.percentile(a,[25,50,75],axis=0);mag=lambda x:(x[:,:,0]>=235)&(x[:,:,1]<10)&(x[:,:,2]>=235)
res=[]
for n,poly,tag in samples:
 im=Image.open(refdir/(n+'.png')).convert('RGB');assert im.size==(480,360);mk=Image.new('1',im.size);ImageDraw.Draw(mk).polygon(poly,fill=1);ref=q(np.array(im)[np.array(mk)])
 f='birdhead-'+tag+'.ppm';a,z,u,v=[np.array(Image.open(j/f)) for j in(base,cand,oldmark,newmark)]
 mask=(mag(u)&~mag(a))|(mag(v)&~mag(z));lab,nl=label(mask);counts=np.bincount(lab.ravel());counts[0]=0;mask=lab==counts.argmax()
 assert mask.sum()>100
 old=int(abs(q(a[mask])-ref).sum());new=int(abs(q(z[mask])-ref).sum());res.append((old,new))
 print(n,tag,'source RGB quartiles',ref.astype(int).tolist(),'native body pixels',int(mask.sum()),'RGB L1',old,'->',new)
print('improved selected local distances',sum(n<o for o,n in res),'of',len(res),'(approximate non-global)')

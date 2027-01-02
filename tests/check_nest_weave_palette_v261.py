"""Approximate local source rim colour comparison, not full-game fidelity.
Reference PNGs are manually cropped supplied C images (480x360)."""
from pathlib import Path
from PIL import Image,ImageDraw
from scipy.ndimage import label
import numpy as np,sys
refdir,base,cand,oldmark,newmark=map(Path,sys.argv[1:])
samples=[
 ('745',((140,122),(156,114),(174,112),(185,116),(201,117),(223,108),(241,117),(238,135),(219,142),(199,148),(174,145),(153,141)),'standing-1-001'),
 ('757',((139,163),(151,153),(170,151),(179,174),(196,180),(219,182),(229,192),(223,199),(185,190),(154,184)),'standing-1-020'),
 ('759',((105,244),(117,211),(139,194),(152,199),(135,222),(160,244),(189,253),(214,243),(238,208),(254,208),(245,257),(222,278),(182,299),(151,281),(116,269)),'standing-1-112'),
 ('759',((340,233),(353,209),(376,198),(398,201),(373,213),(389,240),(420,253),(450,262),(475,262),(475,312),(435,314),(398,300),(370,275),(346,254)),'lowered-1-112')]
q=lambda a:np.percentile(a,[25,50,75],axis=0)
mag=lambda x:(x[:,:,0]>=235)&(x[:,:,1]<10)&(x[:,:,2]>=235)
res=[]
for n,poly,tag in samples:
 im=Image.open(refdir/(n+'.png')).convert('RGB');assert im.size==(480,360)
 mk=Image.new('1',im.size);ImageDraw.Draw(mk).polygon(poly,fill=1);ref=q(np.array(im)[np.array(mk)])
 f='birdhead-'+tag+'.ppm';a,z,u,v=[np.array(Image.open(j/f)) for j in (base,cand,oldmark,newmark)]
 mask=(mag(u)&~mag(a))|(mag(v)&~mag(z));lab,nl=label(mask);counts=np.bincount(lab.ravel());counts[0]=0;mask=lab==counts.argmax()
 assert mask.sum()>100
 old=int(abs(q(a[mask])-ref).sum());new=int(abs(q(z[mask])-ref).sum());res.append((old,new))
 print(n,tag,'source RGB quartiles',ref.astype(int).tolist(),'native rim pixels',int(mask.sum()),'RGB L1',old,'->',new)
print('improved selected local distances',sum(n<o for o,n in res),'of',len(res),'(approximate non-global)')

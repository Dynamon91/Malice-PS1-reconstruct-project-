"""Small, manually selected local colour comparisons; not a fidelity score.
Source PNGs must come from the supplied video, cropped 960x720 x160 and scaled 480x360.
The closest visible native head is identified from a diagnostic render."""
from pathlib import Path
from PIL import Image,ImageDraw
from scipy.ndimage import label
import numpy as np,sys
refdir,base,cand,oldmark,newmark=map(Path,sys.argv[1:])
samples=[
 ('753',((302,173),(349,162),(391,161),(420,167),(427,186),(414,198),(372,201),(323,193),(302,188)),'standing-1-001'),
 ('755',((145,201),(169,184),(202,166),(235,158),(253,171),(250,183),(233,198),(206,214),(170,223)),'standing-1-005'),
 ('762',((8,146),(35,135),(74,120),(113,111),(143,130),(126,171),(92,191),(52,212),(8,217)),'lowered-1-048'),
 ('764',((195,221),(206,210),(231,203),(254,202),(276,207),(296,221),(297,237),(286,252),(263,258),(225,254),(199,246)),'lowered-1-112'),
 ('768',((206,292),(227,278),(248,274),(277,279),(298,289),(308,308),(298,323),(280,334),(248,337),(217,327),(206,312)),'low-1-080')]
q=lambda a:np.percentile(a,[25,50,75],axis=0)
mag=lambda x:(x[:,:,0]>=235)&(x[:,:,1]<10)&(x[:,:,2]>=235)
res=[]
for n,poly,tag in samples:
 im=Image.open(refdir/(n+'.png')).convert('RGB');assert im.size==(480,360)
 mk=Image.new('1',im.size);ImageDraw.Draw(mk).polygon(poly,fill=1);ref=q(np.array(im)[np.array(mk)])
 f='birdhead-'+tag+'.ppm';a,z,u,v=[np.array(Image.open(j/f)) for j in (base,cand,oldmark,newmark)]
 mask=(mag(u)&~mag(a))|(mag(v)&~mag(z));lab,nl=label(mask);counts=np.bincount(lab.ravel());counts[0]=0;mask=lab==counts.argmax()
 assert mask.sum()>1000
 old=int(abs(q(a[mask])-ref).sum());new=int(abs(q(z[mask])-ref).sum());res.append((old,new))
 print(n,tag,'source RGB quartiles',ref.astype(int).tolist(),'native head pixels',int(mask.sum()),'RGB L1',old,'->',new)
assert all(n<o for o,n in res),res
print('PASS all five selected approximate local colour distances improve; not a whole-game score')

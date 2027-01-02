"""Approximate local source palette and convex-boss contrast; supplied image only."""
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np,re,sys
source,b,c,m,bs,cs=map(Path,sys.argv[1:]);im=np.array(Image.open(source).convert('RGB'))
samples=[('upper cast boss',[(105,178),(124,175),(137,187),(130,199),(115,204),(99,194)]),('lower cast boss',[(89,199),(112,201),(124,213),(118,229),(100,232),(89,217)]),('upper centered boss',[(104,185),(122,184),(125,196),(117,202),(103,197)])]
def mask(a):
 r,g,b=a.transpose(2,0,1).astype(int);return (r>g+8)&(b>g+8)&(r>20)&(b>20)
def src(poly):
 m=Image.new('L',(im.shape[1],im.shape[0]));ImageDraw.Draw(m).polygon(poly,fill=1);m=np.array(m).astype(bool);r,g,b=im.transpose(2,0,1).astype(int);m&=(g>=r)&(b>=r)&(g>23)&(b>23);return im[m]
def dist(a,b):return float(np.abs(np.quantile(a,[.25,.5,.75],axis=0)-np.quantile(b,[.25,.5,.75],axis=0)).sum())
old=[];new=[]
for (name,poly),i in zip(samples,[6,2,4]):
 f=f'humanexact-{i}.ppm';aa,zz,vv=[np.array(Image.open(j/f)) for j in (b,c,m)];use=mask(vv)&(~mask(aa)|~mask(zz));a=src(poly);x,y=aa[use],zz[use];p,q=dist(a,x),dist(a,y);old.append(p);new.append(q);print(name,i,len(a),len(x),round(p,1),round(q,1),np.median(a,axis=0),np.median(y,axis=0))
assert sum(x>y for x,y in zip(old,new))==2 and sum(new)<sum(old)
def contrast(a,cx,cy,rx,ry):
 yy,xx=np.mgrid[:a.shape[0],:a.shape[1]];r=np.sqrt(((xx-cx)/rx)**2+((yy-cy)/ry)**2);lum=a@np.array([.2126,.7152,.0722]);return float(np.median(lum[r<.45])-np.median(lum[(r>.8)&(r<1.13)]))
def atlas(p):
 s=p.read_text();q=re.search(r'static const uint16_t day_bat_metal\[4096\][^=]*=\{(.*?)\};',s,re.S);w=np.array([int(x,16)for x in re.findall(r'0x[0-9a-fA-F]+',q.group(1))]).reshape(64,64);return np.stack((w&31,(w>>5)&31,(w>>10)&31),axis=-1)*8
t=contrast(im,113,193,10,8);x=contrast(atlas(bs),31,32,18.4,17.2);y=contrast(atlas(cs),31,32,18.4,17.2)
assert t>0 and x<0 and y>0 and abs(t-y)<abs(t-x)
print('source central bright boss vs surrounding ring contrast',round(t,1),'old/new independent atlas',round(x,1),round(y,1))
print('PASS 2/3 local palette comparisons and raised-boss contrast improve; source crop not exact camera match, not global fidelity')

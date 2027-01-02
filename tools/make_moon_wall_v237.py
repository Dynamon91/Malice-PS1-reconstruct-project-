"""Independent larger weathered wall blocks, C1504--1548 visual study.
Only the existing 64x64 upper wall tile is changed; no source frame pixels.
"""
from pathlib import Path
import re,sys
from PIL import Image,ImageDraw
import numpy as np
from scipy.ndimage import distance_transform_edt,gaussian_filter
S=128;yy,xx=np.mgrid[:S,:S]
# Three uneven courses with mixed widths and nonuniform angled shoulders.
rows=[(-12,40,[-64,38,151]),(35,87,[-14,96,189]),(81,141,[-79,21,139])]
base=15+3*np.sin(xx*.14+yy*.09);hue=np.ones((S,S),int)
for i,(y0,y1,edges) in enumerate(rows):
 for j,(x0,x1) in enumerate(zip(edges,edges[1:])):
  q=(i*11+j*7)%7;d=(i*5+j*3)%9
  points=[(x0+1,y0+7+d//2),(x0+15,y0+2),(x1-13,y0+1+q//2),(x1-2,y0+8),(x1-1-d//3,y1-9),(x1-16,y1-2-q//2),(x0+13,y1-3),(x0+3+d//3,y1-11)]
  m=Image.new('L',(S,S));ImageDraw.Draw(m).polygon(points,fill=255);mask=np.asarray(m)>0;dist=distance_transform_edt(mask);bevel=np.minimum(1,dist/7)**.8
  wobble=4*np.sin(xx*.083+yy*.063+i*2+j)+2.5*np.sin(xx*.19-yy*.085+j*3)
  height=bevel*(10+wobble);dy,dx=np.gradient(gaussian_filter(height,.8));diff=(.85*dx+.72*dy+1.4)/np.sqrt(dx*dx+dy*dy+1)
  rough=19*np.sin(xx*.08+yy*.12+j)+10*np.sin(xx*.28-yy*.19+i)+5*np.sin(xx*.57+yy*.31)
  lum=(112+q*7+65*np.clip(diff/1.5,-.7,1.3)+rough)*bevel+17*(1-bevel)
  base[mask]=lum[mask];hue[mask]=(i+j)%3
v=np.clip(base,10,244);ratios=np.array([[1.,1.,.76],[.85,1.,.73],[1.,.92,.70]]);rgb=np.clip(ratios[hue]*v[...,None],0,255).astype('uint8');wall=np.asarray(Image.fromarray(rgb).resize((64,64),Image.Resampling.LANCZOS)).astype(int)
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path('src/moon_textures.h');s=p.read_text();i=s.index('moon_atlas_stone_palette');j=s.index('};',i);pal=np.array([int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',s[i:j])],dtype=np.uint16);i=s.index('moon_atlas_stone_indices');a=s.index('{',i)+1;j=s.index('};',i);idx=np.array([int(x,16)for x in re.findall(r'0x[0-9a-f]{2}',s[a:j])],dtype=np.uint8).reshape(64,128);old=idx.copy();colors=np.stack([(pal&31)*255/31,((pal>>5)&31)*255/31,((pal>>10)&31)*255/31],axis=1);# Maintain the established room light budget: redistribute broad stone
# luminance to the previous tile's quartile envelope, without copying its shape.
orig=colors[old[:,:64]].max(axis=2);v=wall.max(axis=2).astype(float)
qr=np.linspace(0,1,65);xp=np.quantile(v,qr);fp=np.quantile(orig,qr);un,ind=np.unique(xp,return_index=True)
new=np.interp(v,un,fp[ind]);wall=np.clip(wall*(new/np.maximum(v,1))[...,None],0,255)
idx[:,:64]=np.argmin(((wall[:,:,None,:]-colors[None,None,:,:])**2).sum(3),axis=2).astype('uint8');assert np.array_equal(old[:,64:],idx[:,64:]);print('wall changed RGB555 words',int((pal[old[:,:64]]!=pal[idx[:,:64]]).sum()),'trim unchanged 4096');p.write_text(s[:a]+'\n'+'\n'.join(','.join('0x%02x'%x for x in idx.ravel()[k:k+32])+','for k in range(0,8192,32))+'\n'+s[j:])

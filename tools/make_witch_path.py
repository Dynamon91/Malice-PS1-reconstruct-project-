"""Independent repeating slate path and dark moss tiles for C 375–400.
No captured source pixels are used. Periodic fields avoid square seams.
"""
from pathlib import Path
import numpy as np,re
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter
from scipy.spatial import cKDTree

def make_witch_path():
 rng=np.random.default_rng(640)
 n=64;Y,X=np.mgrid[:n,:n]
 # Broad uneven flagstones, periodic across both tile borders.
 pts=np.array([(x+rng.uniform(-6,6),y+rng.uniform(-5,5)) for y in (5,25,46) for x in (4,25,48)])
 pts%=64
 tiled=np.concatenate([pts+[dx,dy] for dx in (-64,0,64) for dy in (-64,0,64)])
 metric=tiled*np.array([.88,1.08])
 d,ids=cKDTree(metric).query(np.stack([X*.88,Y*1.08],2),k=2)
 cell=ids[:,:,0]%len(pts);gap=d[:,:,1]-d[:,:,0]
 centers=tiled[ids[:,:,0]];ox=X-centers[:,:,0];oy=Y-centers[:,:,1]
 variance=rng.normal(0,7,len(pts))[cell]
 noise=gaussian_filter(rng.normal(0,1,(n,n)),1.0,mode='wrap')*15
 broad=gaussian_filter(rng.normal(0,1,(n,n)),2.5,mode='wrap')*22
 face=np.clip(1-((ox+oy+6)/28),0,1)
 crack=np.clip((gap-.25)/1.8,0,1)
 edge=.22+.78*crack
 stone=np.stack([23+variance*.65+face*8+noise*.42+broad*.2,
                 60+variance+face*9+noise+broad,
                 40+variance*.68+face*5+noise*.62+broad*.65],2)*edge[:,:,None]
 # A few broken shallow fracture veins, dark worn edges instead of flat plates.
 for off in (0,1):
  seam=(np.sin(X*.35+Y*.64+np.sin(Y*.23)*2+off*2.7)>.985)&(gap>3)&((X+Y+off*8)%17<11)
  stone[seam]*=.58
 flag=Image.fromarray(np.uint8(np.clip(stone,0,255)),'RGB')
 g=gaussian_filter(rng.normal(0,1,(n,n)),.75,mode='wrap')*13
 g+=gaussian_filter(rng.normal(0,1,(n,n)),2.0,mode='wrap')*18
 grass=np.stack([4+g*.12,37+g,26+g*.56],2)
 grass=Image.fromarray(np.uint8(np.clip(grass,0,255)),'RGB')
 d=ImageDraw.Draw(grass)
 for _ in range(650):
  y,x=(int(q) for q in rng.integers(0,n,2));c=np.array(grass.getpixel((x,y)),float);c+=np.array([0,5,4])*rng.uniform(.5,1.6)
  d.point((x,y),fill=tuple(np.uint8(np.clip(c,0,255))))
 return flag,grass

if __name__=="__main__":
 flag,grass=make_witch_path()
 p=Path('src/cat_textures.h');s=p.read_text()
 for name,im in [('cat_flagstone_tex',flag),('cat_house_grass_tex',grass)]:
  a=np.array(im,dtype=np.uint16)
  w=((a[:,:,0]>>3)|((a[:,:,1]>>3)<<5)|((a[:,:,2]>>3)<<10)).ravel()
  new=f'static const uint16_t {name}[4096] __attribute__((aligned(4)))={{\n'+'\n'.join(','.join('0x%04x'%v for v in w[i:i+16])+',' for i in range(0,len(w),16))+'\n};'
  s,n=re.subn(r'static const uint16_t '+name+r'\[4096\].*?\};',new,s,count=1,flags=re.S);assert n==1
  if Path('build').is_dir():im.resize((256,256),Image.Resampling.NEAREST).save('build/'+name+'-v064.png')
 p.write_text(s)

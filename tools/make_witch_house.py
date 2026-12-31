"""Locally authored RGB555 masonry and roof for the C witch house.
Procedural staggered rounded masonry with beveled midtones; no video pixels.
"""
from pathlib import Path
import numpy as np,re
from PIL import Image
from scipy.ndimage import gaussian_filter

def make_witch_house():
 r=np.random.default_rng(650)
 Y,X=np.mgrid[:64,:64]
 # Four courses with staggered rounded blocks; vary the joint boundaries.
 y=(Y+2*np.sin(X*.16))%64
 course=np.floor(y/16).astype(int);v=y%16
 shift=(course%2)*8+np.array([0,2,-1,1])[course]
 u=(X+shift+1.35*np.sin(Y*.22))%16
 bid=((X+shift+1.35*np.sin(Y*.22))//16).astype(int)%4+course*4
 # Signed rounded-rectangle distance inside the unit brick.
 px=np.maximum(np.abs(u-8)-5.6,0)
 py=np.maximum(np.abs(v-8)-5.7,0)
 d=2.15-np.hypot(px,py)
 face=np.clip(d/1.8,0,1)
 hi=np.clip((8-u+8-v)/14,-.5,1.0)*np.clip(d,0,1)
 noise=gaussian_filter(r.normal(0,1,(64,64)),.8,mode='wrap')*15
 tile=r.uniform(-18,20,16)[bid]
 col=np.stack([169+tile+hi*43+noise,87+tile*.65+hi*31+noise*.68,44+tile*.44+hi*18+noise*.39],2)
 mortar=np.stack([30+noise*.7,15+noise*.4,19+noise*.45],2)
 wall=Image.fromarray(np.uint8(np.clip(mortar+(col-mortar)*face[:,:,None],0,255)),'RGB')
 Y,X=np.mgrid[:32,:64];row=Y//8;u=(X+(row%2)*5)%11;v=Y%8
 # Curved blue slate with vivid lower lips and darker seams.
 g=gaussian_filter(r.normal(0,1,(32,64)),.8,mode='wrap')*6
 seam=(u==0)|(v==0)
 lip=(v>=6)*1.0
 rr=4+g*.30+lip*3;gg=12+g*.6+lip*12;bb=49+g*1.4+lip*38
 roof=np.stack([rr,gg,bb],2);roof[seam]*=.45
 return wall,Image.fromarray(np.uint8(np.clip(roof,0,255)),'RGB')

if __name__=='__main__':
 p=Path('src/cat_textures.h');s=p.read_text()
 for name,im in zip(('cat_house_wall_tex','cat_house_roof_tex'),make_witch_house()):
  a=np.array(im,dtype=np.uint16)
  w=((a[:,:,0]>>3)|((a[:,:,1]>>3)<<5)|((a[:,:,2]>>3)<<10)).ravel()
  new=f'static const uint16_t {name}[{len(w)}] __attribute__((aligned(4)))={{\n'+'\n'.join(','.join('0x%04x'%v for v in w[i:i+16])+',' for i in range(0,len(w),16))+'\n};'
  s,n=re.subn(r'static const uint16_t '+name+r'\[\d+\].*?\};',new,s,count=1,flags=re.S);assert n==1
  if Path('build').is_dir():im.resize((256,256 if name.endswith('wall_tex') else 128),Image.Resampling.NEAREST).save('build/'+name+'-v065.png')
 p.write_text(s)

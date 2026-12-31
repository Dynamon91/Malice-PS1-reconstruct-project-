"""Independent native feline torso material, based on C460.75/461/462.
Red bridge with small dorsal dark marks and thin pale ventral edge.
No captured pixels; U follows circumference, V follows tail root to head.
"""
from pathlib import Path
import re
import numpy as np
from PIL import Image

def make_body():
 y,x=np.mgrid[:64,:64];u=x*(2*np.pi/64);v=y/63
 b=np.sin(u)
 rng=np.random.default_rng(20261231);grain=rng.normal(0,1.3,(64,64))
 shade=.78+.20*np.cos(u+1.1)
 red=np.stack([211*shade+grain,(37+20*(.5+.5*np.cos(u)))*shade+grain,10*shade+grain],2)
 dark=np.stack([20*shade+grain,7*shade+grain,4*shade+grain],2)
 border=.55+.08*np.sin(v*2*np.pi*4+u*2)+.04*np.sin(v*2*np.pi*9-u*3)
 band=np.zeros((64,64),bool)
 for center,width,phase in ((.16,.045,.8),(.47,.035,2.4),(.77,.035,-1.2)):
  mid=center+.035*np.sin(2*u+phase)+.014*np.cos(5*u-phase)
  taper=np.clip((.27-b+.1)/.70,.10,1)
  band|=(abs(v-mid)<width*(.28+.72*taper)+.006*np.sin(u*11+phase+v*93))
 band &= b<(.24+.09*np.sin(v*2*np.pi*4+u*3))
 # Narrow pale ventral arc; inverting the rig still reveals it.
 pale=b>border
 cream=np.stack([232*shade+grain,207*shade+grain,225*shade+grain],2)
 warm=np.stack([227*shade+grain,188*shade+grain,154*shade+grain],2)
 rgb=np.where(band[:,:,None],dark,red)
 rgb=np.where(((b>border-.09)&~pale)[:,:,None],warm,rgb)
 rgb=np.where(pale[:,:,None],cream,rgb)
 return Image.fromarray(np.uint8(np.clip(rgb,0,255)),'RGB')

if __name__=='__main__':
 body=make_body();words=[(r>>3)|((g>>3)<<5)|((b>>3)<<10) for r,g,b in body.get_flattened_data()]
 p=Path('src/cat_textures.h');s=p.read_text()
 new='static const uint16_t cat_body_tex[4096] __attribute__((aligned(4)))={\n'+'\n'.join(' '+','.join('0x%04x'%x for x in words[i:i+16])+',' for i in range(0,len(words),16))+'\n};'
 s,n=re.subn(r'static const uint16_t cat_body_tex\[4096\] __attribute__\(\(aligned\(4\)\)\)=\{.*?\};',new,s,count=1,flags=re.S)
 assert n==1;p.write_text(s)
 if Path('build').is_dir():body.resize((256,256),Image.Resampling.NEAREST).save('build/cat-body-material.png')

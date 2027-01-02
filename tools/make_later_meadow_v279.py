"""Independent C710–718 meadow: localized pale moss clearings with dark
jade serrated leafy rims. The existing route/keys and geometry remain fixed."""
from pathlib import Path
import numpy as np,sys
from PIL import Image
root=Path(sys.argv[1]);x,y=np.meshgrid(np.linspace(0,1,64),np.linspace(0,1,32));rng=np.random.default_rng(279)
noise=.5*np.sin(x*27+y*13)+.24*np.sin(x*73-y*31)+.17*np.cos(x*52+y*67)
smooth=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
grass=np.stack((10+noise*5,60+noise*20,35+noise*10),-1)
rgb=grass.copy()
# Source shows multiple irregular light clearings, one containing the key.
# Positions are only calibrated visual estimates on our existing bank.
for cx,cy,rx,ry in [(.36,.27,.25,.23),(.78,.68,.19,.26)]:
 u=(x-cx)/rx;v=(y-cy)/ry;ang=np.arctan2(v,u);d=np.sqrt(u*u+v*v)+.08*np.sin(ang*7)+.06*np.cos(ang*13)+noise*.065
 edge=smooth((1.22-d)/.18)*smooth((d-.77)/.19)
 blades=np.maximum(0,np.cos(ang*28+d*17))**2
 rim=np.stack((8+blades*14,40+blades*60,26+blades*25),-1)
 rgb=rgb*(1-edge[...,None])+rim*edge[...,None]
 inside=smooth((.94-d)/.20)
 sand=np.stack((116+noise*21,144+noise*25,53+noise*17),-1)
 rgb=rgb*(1-inside[...,None])+sand*inside[...,None]
rgb+=rng.normal(0,2,(32,64,1));val=np.clip(np.round(rgb/8),0,31).astype(np.uint16);words=(val[:,:,0]|val[:,:,1]<<5|val[:,:,2]<<10).ravel()
pal,idx=np.unique(words,return_inverse=True);assert len(pal)<=256 and np.all(pal)
fmt=lambda a,k:',\n'.join(','.join(f'0x{x:0{k}x}' for x in a[i:i+16]) for i in range(0,len(a),16))
p=root/'src/day_later_meadow_texture.h';indices=idx.astype(np.uint16).reshape(32,64);packed=(indices[:,0::2]|indices[:,1::2]<<8).ravel()
pad=np.zeros(256,dtype=np.uint16);pad[:len(pal)]=pal
p.write_text('/* Independent later meadow color field based on supplied C710-718. Native 8-bit texture in existing 32-word VRAM width. */\n'+f'static const uint16_t later_meadow_clut[256] __attribute__((aligned(4)))={{\n'+fmt(pad,4)+'\n};\nstatic const uint16_t later_meadow_words[1024] __attribute__((aligned(4)))={\n'+fmt(packed,4)+'\n};\n')
print('palette',len(pal));Image.fromarray(np.uint8(np.clip(rgb,0,255))).resize((640,320),Image.Resampling.NEAREST).save('/tmp/v279-meadow-atlas2.png')

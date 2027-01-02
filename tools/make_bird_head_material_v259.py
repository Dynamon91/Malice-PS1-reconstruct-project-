"""Independent native RGB555 study: C753–755 and C762–768.
Only the head's existing 64x64 atlas words change. No source pixels copied."""
import re
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
rng=np.random.default_rng(259)
x,y=np.meshgrid(np.arange(64),np.arange(64))
n=gaussian_filter(rng.normal(0,1,(64,64)),.8)
s=np.zeros((64,64,3),float)
cx,cy=x[:32,:32]-15.5,y[:32,:32]-15.5
ang=np.arctan2(cy,cx);r=np.hypot(cx,cy)/16
# Broad blue-violet and rust areas with irregular painted highlights.
a=gaussian_filter(rng.normal(0,1,(32,32)),2.0);a/=a.std()
blue=np.clip(.68-.037*cx+.22*a,0,1)
rust=np.stack([155+23*np.sin(cx*.29),49+20*np.cos(cy*.31),20+11*np.cos(cx*.41)],-1)
cobalt=np.stack([28+17*a,44+23*a,173+48*a],-1)
s[:32,:32]=rust*(1-blue[...,None])+cobalt*blue[...,None]
line=np.exp(-((cy-1.6*np.sin(cx*.35)-3)**2)/3.2)*.40+np.exp(-((cx+.6*cy+5+1.5*np.sin(cy*.5))**2)/4)*.24
s[:32,:32]=s[:32,:32]*(1-line[...,None])+np.array([145,155,228])*line[...,None]
s[:32,:32]+=n[:32,:32,None]*27
s[:32,32:]=s[:32,:32]
u=x[32:]/64;v=(y[32:]-32)/31
phase=2*np.pi*u
# Stand-side olive wedge; opposite side blue-white skin pattern and warm red rim.
a=gaussian_filter(rng.normal(0,1,(32,64)),2.2,mode='wrap');a/=a.std()
cool=np.clip(.60+.76*np.cos(phase-1.9)+.13*a,0,1)
olive=np.clip(.37+.72*np.cos(phase-4.9),0,1)
warm=np.stack([147+66*(1-v)+15*a,48+38*(1-v)+8*a,15+17*(1-v)+5*a],-1)
green=np.stack([13+49*(1-v)**1.6+7*a,20+63*(1-v)**1.4+9*a,3+14*(1-v)+3*a],-1)
base=warm*(1-olive[...,None])+green*olive[...,None]
field=np.stack([25+69*(1-v)+17*a,48+60*(1-v)+25*a,138+91*(1-v)+34*a],-1)
# Dorsal blue highlight slants over olive side without flattening the lower shade.
dorsal=np.exp(-((v-(.08+.035*np.sin(phase*3)))**2)/.007)*(.62+.38*np.cos(phase-4.9))
cool=np.maximum(cool,dorsal)
# Broad, branching pale blue veins, painted rather than sampled.
vein=np.exp(-((v-(.35+.10*np.sin(phase*3)+.037*a))**2)/.007)
branch=np.exp(-((v-(.56+.21*np.sin(phase*2+1.9)))**2)/.010)*np.clip(.65+.5*np.cos(phase*2),0,1)
light=np.clip(.48*vein+.27*branch,0,.62)*cool
field=field*(1-light[...,None])+np.array([176,185,237])*light[...,None]
s[32:]=base*(1-cool[...,None])+field*cool[...,None]+n[32:,:,None]*26
s=np.uint8(np.clip(s,0,255));rgb=s.astype(np.uint16)>>3;words=rgb[:,:,0]|(rgb[:,:,1]<<5)|(rgb[:,:,2]<<10);words=np.maximum(words,1)
p=Path('src/day_textures.h');txt=p.read_text();pat=r'(static const uint16_t day_bird_head_tex\[4096\][^=]*=\{)(.*?)(\};)'
m=re.search(pat,txt,re.S);assert m and len(re.findall(r'0x[0-9a-fA-F]+',m.group(2)))==4096
body='\n'+''.join(','.join(f'0x{v:04x}' for v in row)+',\n' for row in words.tolist())
p.write_text(txt[:m.start(2)]+body+txt[m.end(2):]);Path('build').mkdir(exist_ok=True);Image.fromarray(s).save('build/bird-head-material-v259.png')

"""Independent silver embossed convex boss for the visible PS1 Bat collar.
Source user-11 shows a raised round boss and dark recess, not a flat spiral.
No source image data embedded. Only the local 64x64 RGB555 metal tile.
"""
from pathlib import Path
import numpy as np,re,sys
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path('src/day_alice_textures.h')
s=p.read_text();rng=np.random.default_rng(272)
y,x=np.mgrid[0:64,0:64]
# Cool steel with mild irregular cast metal grain and bevel.
noise=rng.normal(0,3.8,(64,64))
grain=3*np.sin(x*.31+y*.12)+2*np.sin(y*.34-x*.13)+2*np.sin(x*.18+y*.53)+noise
edge=np.minimum.reduce([x,y,63-x,63-y])
frame=23*np.exp(-((edge-4.1)/2.0)**2)-18*np.exp(-((edge-1)/1.3)**2)
dx=(x-31.0)/18.4;dy=(y-32.0)/17.2;rad=np.sqrt(dx*dx+dy*dy)
# Smooth raised convex disc, dark recessed ring. Light from upper left.
nz=np.sqrt(np.clip(1-dx*dx-dy*dy,0,1))
light=np.maximum(0,-dx*.48-dy*.5+nz*.72)
boss=(rad<1)*(12+47*light+33*np.exp(-((dx+.24)**2+(dy+.27)**2)/.095))
trough=-55*np.exp(-((rad-1.11)/.11)**2)
rim=30*np.exp(-((rad-1.27)/.085)**2)*(0.64+0.36*np.clip(-dx*.32-dy*.42+.5,0,1))
# Thin worn edge highlights and mottled oxidation around the boss.
wear=5*np.sin(x*.13+y*.28)+5*np.cos(x*.29-y*.19)
shade=grain+frame+boss+trough+rim+wear
r=73+shade;g=99+shade*.98;b=128+shade*.94
# Narrow subdued grooves at the face edges, never an authored spiral.
for xx,yy in ((9,11),(54,48),(10,53)):
 k=9*np.exp(-(((x-xx)/2.5)**2+((y-yy)/2.5)**2));r-=k;g-=k*.8;b-=k*.65
a=np.stack((r,g,b),-1);a=np.clip(np.round(a/8),0,31).astype(np.uint16)
words=(a[:,:,0]|(a[:,:,1]<<5)|(a[:,:,2]<<10)).ravel()
assert len(words)==4096 and np.all(words!=0)
fmt=',\n'.join(','.join(f'0x{x:04x}' for x in words[i:i+16]) for i in range(0,len(words),16))
new='static const uint16_t day_bat_metal[4096] __attribute__((aligned(4)))={\n'+fmt+'\n};'
s,n=re.subn(r'static const uint16_t day_bat_metal\[4096\].*?\};',lambda _:new,s,flags=re.S);assert n==1;p.write_text(s)

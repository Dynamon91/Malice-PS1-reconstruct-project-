"""Independently authored rough longitudinal tunnel ridges with warm-light chroma.
Reference C249–251 gives only visible red/amber material cues.
Retain existing warning sign and dust words exactly."""
from pathlib import Path
import math,random,re,numpy as np
from PIL import Image
from pack_texture import write_packed
p=Path('src/wing_late_textures.h');s=p.read_text()
a=s.index('static const uint16_t wing_late_tex_rle');b=s.index('};',a)+2
encoded=[int(x,16) for x in re.findall(r'0x[0-9a-fA-F]+',s[a:b])]
out=[];i=0
while i<len(encoded):
 x=encoded[i];i+=1;k=x&0x7fff
 if x&0x8000:out.extend([encoded[i]]*k);i+=1
 else:out.extend(encoded[i:i+k]);i+=k
assert len(out)==8192
atlas=np.array(out,np.uint16).reshape(64,128);before=atlas[:,64:].copy()
rng=random.Random(61149);im=Image.new('RGB',(64,64));pix=im.load()
for y in range(64):
 for x in range(64):
  # Irregular elongated branching surface ridges, not horizontal bands.
  warp=.65*math.sin(y*math.tau/64+x*.17)+.35*math.sin(y*math.tau*3/64)+.25*math.sin(x*.45-y*math.tau/64)
  v=x+warp
  r=.5+.5*math.sin(v*.84+1.25*math.sin(v*.17))
  ridge=r**3
  fine=(.5+.5*math.cos(v*1.77+math.sin(y*.6)))**6
  patch=.65+.35*math.sin(y*.33+x*.2)
  n=rng.uniform(-7,7)
  R=9+ridge*(155+34*patch)+fine*37+n
  G=1+ridge*(110+45*patch)+fine*44+n*.3
  B=1+ridge*11+fine*5
  pix[x,y]=(max(8,min(255,int(R))),max(0,min(255,int(G))),max(0,min(255,int(B))))
q=np.array(im,dtype=np.uint16)
atlas[:,:64]=((q[:,:,0]>>3)|((q[:,:,1]>>3)<<5)|((q[:,:,2]>>3)<<10))
assert (atlas[:,:64]!=0).all() and np.array_equal(atlas[:,64:],before)
with p.open('w') as f:
 f.write('/* Independent longitudinal tunnel material; original local sign and dust unchanged. */\n')
 write_packed(f,'wing_late_tex_rle',atlas.ravel());f.write('\n\n'+s[b:].lstrip('\n'))
im.save('build/wing-tunnel-material.png')

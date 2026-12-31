"""Independently authored opaque/transparent PS1 flame-ribbon tile.
Reference C249–251 suggests red outer tongues, bright yellow cores,
and irregular transparent openings. No source pixels."""
from pathlib import Path
from PIL import Image
import numpy as np,math,re,random
p=Path('src/wing_textures.h');s=p.read_text();i=s.index('static const uint16_t wing_atlas_tex');j=s.index('};',i)+2
a=np.array([int(x,16) for x in re.findall(r'0x[0-9a-fA-F]+',s[i:j])],np.uint16).reshape(128,128)
before=a.copy();im=Image.new('RGB',(64,64));pix=im.load();rng=random.Random(61151)
# Several irregular tongues from a bright lower base. Texture V is
# top-to-bottom, so narrow upper peaks and broad lower cores.
tongues=[(9,30,7),(23,3,8),(39,15,10),(53,25,7)]
for y in range(64):
 for x in range(64):
  strength=0
  for cx,tip,w in tongues:
   if y<tip:continue
   f=(y-tip)/max(1,63-tip)
   center=cx+math.sin(y*.20+cx*.11)*(1.7+1.4*(1-f))+2.1*math.sin(y*.095+cx)
   width=(1.1+w*f**.7)*(1+.12*math.sin(y*.71+cx))
   q=1-abs(x-center)/max(1,width)
   strength=max(strength,q)
  if y>=58:strength=max(strength,.34+.21*math.sin(x*.27+y*.7)+(y-58)*.045)
  if strength<=.04:continue
  strength=min(1,max(0,strength+rng.uniform(-.045,.045)))
  red=int(154+101*min(1,strength*2))
  green=int(7+242*strength**2.25)
  blue=int(1+44*strength**6)
  pix[x,y]=(red,green,blue)
q=np.array(im,dtype=np.uint16);a[64:,64:]=(q[:,:,0]>>3)|((q[:,:,1]>>3)<<5)|((q[:,:,2]>>3)<<10)
assert np.array_equal(a[:64,:],before[:64,:]) and np.array_equal(a[64:,:64],before[64:,:64])
with p.open('w') as f:
 f.write(s[:i]);f.write('static const uint16_t wing_atlas_tex[16384] __attribute__((aligned(4)))={\n')
 vals=a.ravel()
 for k in range(0,len(vals),16):f.write(','.join(f'0x{v:04x}' for v in vals[k:k+16])+',\n')
 f.write('};');f.write(s[j:])
im.save('build/wing-tunnel-flame.png')

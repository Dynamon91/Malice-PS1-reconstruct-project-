"""New RGB555 texture studies based on observed palette, not captured pixels."""
from pathlib import Path
import math,random
r=random.Random(3207)
pix=[]
for y in range(64):
 for x in range(128):
  i=x//32; u=x%32; n=r.randrange(-9,10)+int(15*math.sin(u*.39+y*.12)+9*math.sin(u*.23-y*.31))
  if i==0: rgb=(149+n//3,99+n//3,30+n//5)
  elif i==1:
   w=max(0,min(1,.6+.24*math.sin(u*.16+y*.065)+.2*math.cos(u*.18-y*.087)))
   rgb=tuple(int(a*(1-w)+b*w+n//4) for a,b in zip((150,99,30),(72,79,22)))
  elif i==2:
   # Pale bark with clustered dark lower edge and irregular patches, not stripes.
   v=y/63
   dark=max(0,min(1,.10+.55*(v>.79)+.27*math.sin(u*.26+y*.08)+.19*math.cos(u*.4-y*.15)))
   rgb=tuple(int(a*(1-dark)+b*dark+n//3) for a,b in zip((228,217,208),(36,28,33)))
  else:
   v=int(22*math.sin(u*.18+y*.13)+17*math.sin(y*.38))
   rgb=(95+n+v,30+n+v//2,148+n+v)
  pix.append(sum((max(0,min(255,c))>>3)<<(k*5) for k,c in enumerate(rgb)))
Path('src/sand_late_textures.h').write_text('/* Independent RGB555 material atlas, no source-frame pixels. */\nstatic const unsigned short sand_late_tex[8192] __attribute__((aligned(4)))={\n'+''.join(','.join(f'0x{v:04x}' for v in pix[i:i+16])+',\n' for i in range(0,len(pix),16))+'};\n')

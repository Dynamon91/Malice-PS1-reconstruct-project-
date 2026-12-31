"""New RGB555 texture studies based on observed palette, not captured pixels."""
from pathlib import Path
import math,random
r=random.Random(3207)
pix=[]
for y in range(64):
 for x in range(128):
  i=x//32; u=x%32; n=r.randrange(-9,10)+int(15*math.sin(u*.39+y*.12)+9*math.sin(u*.23-y*.31))
  if i==0:
   a=u*2*math.pi/32;b=y*2*math.pi/64
   patch=math.sin(2*a+.7*math.sin(b))+.65*math.cos(3*b-a)+.35*math.sin(5*a+2*b)
   fine=.35*math.sin(9*a+7*b)+.25*math.cos(11*a-5*b)
   rgb=(136+int(5*patch+4*fine+n/8),112+int(5*patch+4*fine+n/8),max(0,int(5+3*fine)))
  elif i==1:
   w=max(0,min(1,.6+.24*math.sin(u*.16+y*.065)+.2*math.cos(u*.18-y*.087)))
   rgb=tuple(int(a*(1-w)+b*w+n//4) for a,b in zip((150,99,30),(72,79,22)))
  elif i==2:
   # Pale cool rock/bark motif from C876/C880; broad irregular
   # mottling and a jagged mossy black lower edge (independent art).
   a=u*2*math.pi/32;b=y*2*math.pi/64;v=y/63
   edge=.77+.10*math.sin(1*a+.55*math.sin(b))+.045*math.cos(3*a+2*b)
   patch=math.sin(a+1.35*b)+.68*math.cos(2*b-a)+.42*math.sin(3*a+2*b)
   seam=abs(math.sin(1.7*a+.75*math.sin(2*b)+.37*math.cos(b+a)))
   if v>edge:
    rgb=[(10,12,8),(20,28,12),(30,40,16),(43,53,22)][max(0,min(3,int(1.7+patch+n/55)))]
   else:
    shade=max(0,min(8,int(5.5+1.45*patch-.6*(seam<.18)-2.5*max(0,(v-.48)/.25)+n/55)))
    rgb=[(22,21,35),(36,35,57),(57,55,83),(77,73,100),(102,94,119),(132,121,144),(162,148,165),(191,179,187),(220,211,198)][shade]
  else:
   v=int(22*math.sin(u*.18+y*.13)+17*math.sin(y*.38))
   rgb=(95+n+v,30+n+v//2,148+n+v)
  pix.append(sum((max(0,min(255,c))>>3)<<(k*5) for k,c in enumerate(rgb)))
from pack_indexed import write_indexed
with open('src/sand_late_textures.h','w') as f:
 f.write('/* Independent RGB555, losslessly indexed; no captured pixels. */\n')
 write_indexed(f,'sand_late_tex',pix)

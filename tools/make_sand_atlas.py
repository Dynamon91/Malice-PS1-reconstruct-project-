"""Independent native RGB555 sand, moss, rock and ramp materials."""
from pathlib import Path
import math,random
r=random.Random(3107)
pixels=[]
for y in range(64):
 for x in range(128):
  i=x//32; u=x%32
  n=r.randint(-11,11)+int(12*math.sin(u*.32+y*.13)+7*math.sin(u*.57-y*.36))
  if i==0:
   a=u*2*math.pi/32;b=y*2*math.pi/64
   patch=math.sin(2*a+.7*math.sin(b))+.65*math.cos(3*b-a)+.35*math.sin(5*a+2*b)
   fine=.35*math.sin(9*a+7*b)+.25*math.cos(11*a-5*b)
   rgb=(123+int(5*patch+5*fine+n/5),68+int(4*patch+4*fine+n/7),max(0,int(2+2*fine)))
  elif i==1: rgb=(51+n,68+n,13+n//2)
  elif i==2:
   v=int(16*math.cos(u*.78+math.sin(y*.16)*1.6))
   rgb=(39+n+v,30+n+v,47+n+v)
  else:
   v=int(19*math.sin(u*.61+math.sin(y*.21)*2))
   rgb=(54+n+v,46+n+v,92+n+v)
  pixels.append(sum((max(0,min(255,c))>>3)<<(5*k) for k,c in enumerate(rgb)))
from pack_indexed import write_indexed
with open('src/sand_textures.h','w') as f:
 f.write('/* Independent RGB555, losslessly indexed; no captured pixels. */\n')
 write_indexed(f,'sand_tex',pixels)

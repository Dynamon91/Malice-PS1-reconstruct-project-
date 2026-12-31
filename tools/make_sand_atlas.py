"""Independent native RGB555 sand, moss, rock and ramp materials."""
from pathlib import Path
import math,random
r=random.Random(3107)
pixels=[]
for y in range(64):
 for x in range(128):
  i=x//32; u=x%32
  n=r.randint(-11,11)+int(12*math.sin(u*.32+y*.13)+7*math.sin(u*.57-y*.36))
  if i==0: rgb=(135+n,80+n,25+n//2)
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

"""Independent native RGB555 warm bark, dark ground, violet growth and red wood-ring studies."""
from pathlib import Path
import math,random
r=random.Random(61933)
pixels=[]
for y in range(64):
 for x in range(128):
  i=x//32;u=x%32;n=r.randint(-6,6)
  w=math.sin(u*.19+1.6*math.sin(y*.045))+math.sin(u*.09+y*.067)
  if i==0: rgb=(122+int(w*17)+n,80+int(w*10)+n,27+int(w*4)+n)
  elif i==1:
   rgb=(62+int(w*12)+n,19+int(w*4)+n,11+int(w*2)+n)
  elif i==2:
   v=math.sin(y*.065+1.2*math.sin(u*.13))
   rgb=(69+int(v*21)+n,13+int(v*4)+n,110+int(v*17)+n)
  else:
   v=math.sin(u*.23+y*.13+math.sin(y*.19)*1.4)
   rgb=(129+int(v*25)+n,11+int(v*5)+n,52+int(v*12)+n)
  pixels.append(sum((max(0,min(255,c))>>3)<<(5*k) for k,c in enumerate(rgb)))
rings=[]
for y in range(64):
 for x in range(64):
  dx=x-31.5;dy=y-31.5;ang=math.atan2(dy,dx)
  rad=math.hypot(dx,dy)+1.2*math.sin(ang*7)+.9*math.sin(ang*11+math.hypot(dx,dy)*.19)
  n=r.randrange(-6,7);v=(.5+.5*math.sin(rad*1.1))**1.8;f=max(0,1-rad/43)
  rgb=(int(100+110*v+42*f+n),int(48+34*v+10*f+n),int(20+14*v+n))
  rings.append(sum((max(0,min(255,c))>>3)<<(5*k) for k,c in enumerate(rgb)))
from pack_texture import write_packed
with open('src/fire_textures.h','w') as f:
 f.write('/* Independent RGB555 native palette studies; no captured video pixels. */\n')
 write_packed(f,'fire_atlas_rle',pixels);write_packed(f,'fire_rings_rle',rings)

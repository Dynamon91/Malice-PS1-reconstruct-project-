"""Independent native RGB555 deep blue fluted stone and double collar material."""
from pathlib import Path
from PIL import Image
from pack_texture import write_packed
import math
w,h=32,64
im=Image.new('RGB',(w,h))
out=[]
for y in range(h):
 for x in range(w):
  # Two broad curved flutes per existing column face, with a coherent
  # periodic edge. A carved collar at each end is a distinct pattern.
  v=y/63
  phase=math.tau*(x/16+0.19*math.sin(math.pi*v)+.075*math.sin(math.tau*v)+.026*math.sin((y//3)*1.3))
  wave=(.5+.5*math.cos(phase))**1.3
  lip=(.5+.5*math.cos(phase+.88))**3
  marble=math.sin(x*.71+y*.37)+.5*math.cos(y*.28-x*.31)+.75*math.sin((x//3)*1.7+(y//4)*.79)
  if y in (0,1,2,61,62,63):
   base=(3,11,30);gain=.23
  elif y in (3,4,5,58,59,60):
   base=(9,26,68);gain=.67
  elif y in (6,7,56,57):
   base=(1,7,22);gain=.14
  elif y in (8,9,10,53,54,55):
   base=(8,24,61);gain=.64
  else:
   base=(1,11,34);gain=1
  rgb=tuple(max(0,min(255,round(a+gain*(b*wave+c*lip+d*marble)))) for a,b,c,d in zip(base,(32,61,103),(10,20,25),(3,4,6)))
  word=(rgb[0]>>3)|((rgb[1]>>3)<<5)|((rgb[2]>>3)<<10)
  assert word
  out.append(word);im.putpixel((x,y),tuple(((word>>s)&31)*8 for s in (0,5,10)))
with open('src/escort_pillar_texture.h','w') as f:
 f.write('/* Independent RGB555 blue fluted stone collar material; no captured pixels. */\n')
 write_packed(f,'escort_pillar_rle',out)
im.save('build/escort-pillar-texture.png')

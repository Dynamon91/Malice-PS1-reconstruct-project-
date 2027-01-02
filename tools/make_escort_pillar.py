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
  # C1329/1333: approximately one broad rounded flute per face,
  # stone mottling and a double horizontal collar, not narrow pinstripes.
  v=y/63
  phase=math.tau*(x/32+.16*math.sin(math.pi*v)+.065*math.sin(math.tau*v)+.021*math.sin((y//4)*1.3))
  wave=(.5+.5*math.cos(phase))**1.05
  lip=(.5+.5*math.cos(phase+1.15))**3.8
  stone=math.sin(x*.31+y*.15)+.65*math.cos(y*.28-x*.24)+.55*math.sin((x//3)*1.1+(y//4)*.83)
  # A curved raised collar with worn highlights running along its arc.
  d=min(y,63-y)+1.2*math.sin(x*.24+v)
  if d<2.8:
   base=(3,8,24);gain=.24
  elif d<5.7:
   base=(9,24,66);gain=.63
  elif d<7.7:
   base=(1,5,20);gain=.12
  elif d<11.2:
   base=(7,22,57);gain=.60
  else:
   base=(2,10,29);gain=1
  rgb=tuple(max(0,min(255,round(a+gain*(b*wave+c*lip+d*stone)))) for a,b,c,d in zip(base,(39,70,126),(13,25,28),(6,9,13)))
  word=(rgb[0]>>3)|((rgb[1]>>3)<<5)|((rgb[2]>>3)<<10)
  assert word
  out.append(word);im.putpixel((x,y),tuple(((word>>s)&31)*8 for s in (0,5,10)))
with open('src/escort_pillar_texture.h','w') as f:
 f.write('/* Independent RGB555 blue fluted stone collar material; no captured pixels. */\n')
 write_packed(f,'escort_pillar_rle',out)
im.save('build/escort-pillar-texture.png')

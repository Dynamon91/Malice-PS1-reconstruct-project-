"""Independent native root bark, moss fringe and moss RGB555 material."""
import math
from PIL import Image
from pack_texture import write_packed
im=Image.new('RGB',(96,64));words=[]
def clamp(x,a,b):return max(a,min(b,x))
def bark(x,y):
 # Broad uneven rectangular bark scales following the curve, with the
 # staggered rows visible in C1313; no captured image pixels.
 row=y//5;shift=(row*3)%8
 col=((x+shift)%32)//4
 a=math.sin(col*2.7+row*1.6)+.58*math.cos(col*.77-row*2.2)
 s=math.sin((x+y*.22)*math.tau/32)+.41*math.cos(y*math.tau/16)
 return (max(0,round(3+2*a)),round(63+12*a+9*s),round(66+13*a+8*s))
def moss(x,y):
 row=y//4;col=((x+row*3)%32)//4
 a=math.sin(col*2.2+row*2.7)+.62*math.cos(col*1.3-row*.9)
 t=math.sin(x*.55+y*.11)+math.cos(y*.28-x*.13)
 return (max(0,round(2+2*a)),round(65+17*a+10*t),max(0,round(8+5*a+3*t)))
for y in range(64):
 for X in range(96):
  tile=X//32;x=X%32
  if tile==0:c=bark(x,y)
  elif tile==2:c=moss(x,y)
  else:
   # Patchy scalloped leaf fringe merging into the moss cap.
   bound=21+round(4*math.sin(y*.19)+3*math.sin((y//4)*.7))
   if x>=bound:c=moss(x,y)
   elif x>=bound-3:c=(2,27+((y//3)%4)*7,4)
   else:c=bark(x,y)
  r,g,b=[clamp(int(q),0,255) for q in c]
  w=(r>>3)|((g>>3)<<5)|((b>>3)<<10)
  assert w and w<0x8000
  words.append(w);im.putpixel((X,y),tuple(((w>>s)&31)*8 for s in (0,5,10)))
with open('src/escort_root_texture.h','w') as f:
 f.write('/* Independent RGB555 teal bark, moss fringe and moss cap; no captured pixels. */\n')
 write_packed(f,'escort_root_rle',words)
im.save('build/escort-root-texture.png')

"""Independent native root bark, moss fringe and moss RGB555 material."""
import math
from PIL import Image
from pack_texture import write_packed
im=Image.new('RGB',(96,64));words=[]
def clamp(x,a,b):return max(a,min(b,x))
def bark(x,y):
 # C1314: broad turquoise organic root with irregular bark mottling
 # and curving grain. Avoid obvious repeated rectangular checker tiles.
 # Authored continuous low-frequency warp, no source-frame pixels.
 u=x+2.7*math.sin(y*.106)+1.2*math.sin(y*.28+.7)
 grain=math.sin(u*.32+y*.065)+.48*math.sin(u*.51-y*.10+1.6)
 patch=math.sin(x*.18+y*.21)+.62*math.cos(x*.42-y*.135)+.35*math.sin(x*.76+y*.47)
 fissure=max(0,math.sin(u*.44+y*.12+2.8)-.58)
 broad=.58*grain+.72*patch
 fine=math.sin(x*1.41+y*.83)+.55*math.cos(x*.94-y*1.23)
 return (max(0,round(4+2.2*broad+1.5*fine)),round(67+13*broad-13*fissure+4*fine),round(59+14*broad-10*fissure+4*fine))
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

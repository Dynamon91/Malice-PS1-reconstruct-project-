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
# Irregular tapered leaf clusters in the narrow visible moss strip.
# Wrapped centers keep the atlas seam continuous; shape not copied from footage.
import random
rng=random.Random(13145)
leaves=[]
for _ in range(115):
 cx=rng.uniform(0,32);cy=rng.uniform(0,64)
 theta=rng.uniform(-1.35,1.35);length=rng.uniform(2.0,6.0);width=rng.uniform(.8,2.1)
 leaves.append((cx,cy,math.cos(theta),math.sin(theta),length,width,rng.uniform(0.65,1.15)))
def moss(x,y):
 broad=math.sin(x*.29+y*.12)+.52*math.cos(x*.43-y*.19)
 g=68+12*broad;rr=3;bb=7+3*broad
 for cx,cy,c,s,l,w,shade in leaves:
  dx=(x-cx+16)%32-16;dy=(y-cy+32)%64-32
  along=dx*s+dy*c;across=dx*c-dy*s
  end=abs(along)/l
  if end>=1:continue
  taper=w*(1-end)*(.8+.2*math.cos(along/l*math.pi/2))+.25
  if abs(across)>taper:continue
  ridge=max(0,1-abs(across)/taper)
  g=max(g,(89+34*ridge+20*(1-end)+14*broad)*shade)
  rr=max(rr,7+5*ridge);bb=max(bb,10+19*ridge+6*broad)
 return (round(rr),round(g),round(bb))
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

"""Independent native RGB555 broad-leaf moss for C's late green clearing."""
from PIL import Image,ImageDraw
from pack_texture import write_packed
import random,math
r=random.Random(3813)
size=64;im=Image.new('RGB',(size,size));p=im.load()
for y in range(size):
 for x in range(size):
  a=math.sin(x*math.tau/32+y*math.tau/64)+.6*math.cos(x*math.tau/16-y*math.tau/32)
  g=max(18,round(40+6*a+3*math.sin((x//3)*2.1+(y//3)*1.3)))
  p[x,y]=(max(0,round(2+a)),g,max(0,round(2+a*.7)))
d=ImageDraw.Draw(im)
# Periodic independent layered leaf forms, larger than the prior dense
# needle-like foliage. Each broad leaf has a dark edge, two surfaces
# and a short tapered vein; no captured image pixels.
for _ in range(72):
 cx=r.randrange(size);cy=r.randrange(size);a=r.random()*math.tau
 l=r.uniform(7,15);w=r.uniform(2.2,4.7);g=r.randrange(54,111)
 dx,dy=math.cos(a),math.sin(a);nx,ny=-dy,dx
 def point(u,v,ox=0,oy=0):return (cx+dx*u+nx*v+ox,cy+dy*u+ny*v+oy)
 for ox in (-size,0,size):
  for oy in (-size,0,size):
   shape=[point(-l*.55,0,ox,oy),point(-l*.12,-w*.82,ox,oy),point(l*.2,-w*.9,ox,oy),point(l*.55,0,ox,oy),point(l*.15,w,ox,oy),point(-l*.24,w*.62,ox,oy)]
   d.polygon(shape,fill=(3,max(18,g//2),3))
   left=[point(-l*.47,0,ox,oy),point(-l*.08,-w*.71,ox,oy),point(l*.17,-w*.69,ox,oy),point(l*.47,0,ox,oy)]
   right=[point(-l*.47,0,ox,oy),point(l*.47,0,ox,oy),point(l*.13,w*.81,ox,oy),point(-l*.2,w*.46,ox,oy)]
   d.polygon(left,fill=(g//8,max(18,g-14),g//15))
   d.polygon(right,fill=(g//7,g,g//13))
   d.line([point(-l*.35,0,ox,oy),point(l*.29,0,ox,oy)],fill=(g//7,min(116,g+8),g//13),width=1)
pix=[(a>>3)|((b>>3)<<5)|((c>>3)<<10) for a,b,c in im.get_flattened_data()]
assert len(pix)==4096 and all(0<x<0x8000 for x in pix)
with open('src/escort_green_textures.h','w') as f:
 f.write('/* Independent RGB555 broad leaf ground; no source-frame pixels. */\n');write_packed(f,'escort_green_rle',pix)
im.save('build/escort-green-atlas.png')

"""Independent native RGB555 leaf-covered ground for C's bright green clearing."""
from PIL import Image,ImageDraw
from pack_texture import write_packed
import random,math
r=random.Random(3813);im=Image.new('RGB',(64,64));p=im.load()
for y in range(64):
 for x in range(64):
  n=r.randint(-8,8)+int(12*math.sin(x*.17+y*.13)+9*math.sin(x*.41-y*.24))
  p[x,y]=(max(0,20+n//3),max(0,82+n),max(0,19+n//3))
d=ImageDraw.Draw(im)
for _ in range(185):
 x=r.randrange(64);y=r.randrange(64);a=r.random()*math.tau;l=r.randrange(3,10);g=r.randrange(85,163);dx=math.cos(a)*l;dy=math.sin(a)*l
 d.polygon([(x,y),(x+dx*.5-dy*.27,y+dy*.5+dx*.27),(x+dx,y+dy),(x+dx*.5+dy*.27,y+dy*.5-dx*.27)],fill=(g//5,g,g//7))
 d.line((x,y,x+dx,y+dy),fill=(g//4,min(175,g+12),g//6))
pix=[(a>>3)|((b>>3)<<5)|((c>>3)<<10) for a,b,c in im.get_flattened_data()]
with open('src/escort_green_textures.h','w') as f:
 f.write('/* Independent RGB555 leaf ground; no source-frame pixels. */\n');write_packed(f,'escort_green_rle',pix)
im.save('build/escort-green-atlas.png')

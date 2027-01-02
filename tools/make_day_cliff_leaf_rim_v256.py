"""Independently authored opaque/transparent PS1 grass leaf fringe, C725–728."""
from pathlib import Path
from PIL import Image,ImageDraw
from pack_indexed import write_indexed
import random,math
r=random.Random(725728)
# Transparent outside the actual irregular drooping blades.
im=Image.new('RGB',(32,32),(0,0,0));d=ImageDraw.Draw(im)
for y in range(9):
 for x in range(32):
  n=math.sin(x*.51+y*.34)+.5*math.sin(x*1.1-y*.67)
  im.putpixel((x,y),(max(1,round(10+3*n)),round(35+8*n),round(21+5*n)))
# Layer overlapping blades, staggered across the grass lip. Each has
# a taper, dark edge and narrow cyan-green midrib.
for j in range(4):
 for i in range(9):
  x=round(i*32/9+r.uniform(-1.6,1.6));y=3+j*3+r.randrange(-2,3)
  length=r.randrange(9,19);bend=r.randrange(-6,7);width=r.randrange(2,5)
  tip=(x+bend,y+length)
  col=(r.randrange(3,14),r.randrange(29,60),r.randrange(20,40))
  hi=(r.randrange(8,24),r.randrange(50,90),r.randrange(32,57))
  for shift in (-32,0,32):
   a=x+shift;tx=tip[0]+shift;ty=tip[1]
   pts=[(a-width,y),(a+width,y),(a+bend//2+width//2,y+length//2),(tx,ty),(a+bend//2-width//2,y+length//2)]
   d.polygon(pts,fill=col)
   d.line([(a,y),(a+bend//2,y+length//2),(tx,ty-1)],fill=hi,width=1)
words=[]
for rr,g,b in im.getdata():
 w=(rr>>3)|((g>>3)<<5)|((b>>3)<<10)
 if (rr or g or b) and not w:w=0x8000
 words.append(w)
with Path('src/day_cliff_leaf_rim_texture.h').open('w')as f:
 f.write('/* Independent RGB555 leaf fringe; zero is transparent. */\n');write_indexed(f,'day_cliff_leaf_rim',words)
im.save('build/day-cliff-leaf-rim.png')
print('palette',len(set(words)),'transparent',words.count(0))

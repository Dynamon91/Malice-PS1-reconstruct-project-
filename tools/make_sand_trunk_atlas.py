"""Independent warped PS1-era cool bark motifs, not extracted source pixels."""
import math,random
from PIL import Image
from pack_indexed import write_indexed
rng=random.Random(990835);w=h=64
im=Image.new('RGB',(w,h));words=[]
blue=[(2,3,10),(4,5,21),(6,8,36),(9,12,52),(13,16,67),(19,23,83),(25,28,95),(34,36,113)]
green=[(2,5,3),(4,9,5),(6,13,7),(9,20,11),(13,26,13),(17,34,17),(24,44,22),(31,55,30)]
for y in range(h):
 for x in range(w):
  u=(x%32)*2*math.pi/32;v=y*2*math.pi/64;late=x>=32
  drift=.42*math.sin(1.7*v)+.19*math.sin(3*v+u)
  warped=u+drift+.12*math.sin(3*u+v)
  crease=abs(math.sin(2.7*warped+.3*math.sin(v)))
  broad=math.sin(2*warped+.5*math.sin(2*v))+.58*math.cos(3*v-u)
  n=rng.random()
  level=max(0,min(7,int(3.2+1.35*broad+.9*n-(2.3 if crease<.18 else .7 if crease<.37 else 0))))
  if math.cos(2*v+u)+math.sin(3*u-v)>1.65:level=max(0,level-2)
  rgb=(green if late else blue)[level];r,g,b=(q>>3 for q in rgb);word=r|(g<<5)|(b<<10)
  if not word:word=1<<10 if not late else 1<<5
  words.append(word);im.putpixel((x,y),(r*8,g*8,b*8))
with open('src/sand_trunk_texture.h','w') as f:
 f.write('/* Independent cool blue early bark and dark green late bark. */\n');write_indexed(f,'sand_trunk_tex',words)
im.save('build/sand-trunk-atlas.png')

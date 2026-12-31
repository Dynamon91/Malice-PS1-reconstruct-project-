"""Independent native RGB555 rough slate, pale layer and moss cap."""
import math,random
from PIL import Image
from pack_indexed import write_indexed
rng=random.Random(9845);w,h=96,64;im=Image.new('RGB',(w,h));words=[]
def clamp(v,a,b):return max(a,min(b,v))
# Restrained discrete color ramps keep a compact lossless dictionary.
side=[(12,10,19),(20,18,30),(29,27,42),(40,35,52),(55,44,65),(69,59,80),(89,73,95),(109,93,115)]
pale=[(32,26,47),(52,43,73),(75,63,94),(98,82,117),(125,106,140),(153,131,160),(180,154,177),(211,180,200)]
moss=[(12,16,2),(22,28,5),(31,39,7),(43,52,9),(56,65,13),(69,80,17),(86,97,22),(108,116,32)]
for y in range(h):
 for x in range(w):
  tile=x//32;u=x%32;a=u*2*math.pi/32;b=y*2*math.pi/64
  slab=math.sin(5*b+1.6*math.sin(2*a)+.5*math.sin(3*a+2*b))
  n=rng.random();field=math.sin(2*a+b)+.7*math.cos(3*b-a)+.4*math.sin(5*a+3*b)
  if tile==0:q=clamp(int(2.6+1.2*slab+1.1*field+2*n),0,7);rgb=side[q]
  elif tile==1:q=clamp(int(3.9+1.20*slab+1.15*field+1.4*n),0,7);rgb=pale[q]
  else:q=clamp(int(3.0+1.1*field+.6*slab+2.0*n),0,7);rgb=moss[q]
  r,g,b=(v>>3 for v in rgb);v=r|(g<<5)|(b<<10);assert v and v<0x8000
  words.append(v);im.putpixel((x,y),(r*8,g*8,b*8))
with open('src/sand_rock_texture.h','w') as f:
 f.write('/* Independent RGB555 slate and two rock cap motifs, lossless indexed. */\n')
 write_indexed(f,'sand_rock_tex',words)
im.save('build/sand-rock-texture.png')

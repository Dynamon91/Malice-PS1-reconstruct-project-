"""Independent mottled dark chamber surface with copper/green flecks."""
from PIL import Image,ImageDraw,ImageFilter
import random,math
r=random.Random(1627);im=Image.new('RGB',(64,64));p=im.load()
for y in range(64):
 for x in range(64):
  n=math.sin(x*.48)*math.cos(y*.36)*8+r.randrange(-6,7)
  p[x,y]=(max(0,int(16+n)),max(0,int(30+n)),max(0,int(12+n)))
d=ImageDraw.Draw(im)
for i in range(280):
 x=r.randrange(64);y=r.randrange(64);w=r.randrange(1,6);h=r.randrange(1,4)
 shade=r.randrange(25,112)
 colors=[(shade,shade*2//3,shade//4),(shade//3,shade,shade//3),(shade,shade//3,shade//6)]
 d.polygon([(x,y),(x+w,y+1),(x+w-1,y+h),(x,y+h-1)],fill=colors[i%3])
im=im.filter(ImageFilter.GaussianBlur(.35));im.save('build/moon-chamber-atlas.png')
px=[(a>>3)|((b>>3)<<5)|((c>>3)<<10) for a,b,c in im.get_flattened_data()]
with open('src/moon_chamber_texture.h','w') as f:
 f.write('/* Independent dark mottled floor material, 64x64. */\nstatic const uint16_t moon_chamber_tex[4096] __attribute__((aligned(4)))={\n')
 for i in range(0,len(px),16):f.write(','.join('0x%04x'%v for v in px[i:i+16])+',\n')
 f.write('};\n')

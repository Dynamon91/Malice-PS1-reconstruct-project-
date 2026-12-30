"""Independent low-resolution mossy ruin and dark timber materials (not video pixels)."""
from PIL import Image,ImageDraw,ImageFilter
import random,math
r=random.Random(1571)
im=Image.new('RGB',(128,64)); pix=im.load()
for y in range(64):
 for x in range(64):
  n=math.sin(x*.31)*math.sin(y*.27)*16+math.sin(x*.73+y*.41)*7+r.randrange(-13,14)
  pix[x,y]=(max(0,int(37+n)),max(0,int(74+n*1.6)),max(0,int(32+n*.9)))
d=ImageDraw.Draw(im)
for _ in range(220):
 x=r.randrange(64);y=r.randrange(64);q=r.randrange(3,8)
 d.ellipse((x,y,x+q,y+q*.5),fill=(r.randrange(24,56),r.randrange(65,118),r.randrange(20,46)))
for k in range(8):
 x=r.randrange(64);y=r.randrange(64);d.line([(x,y),(x+3,y+8),(x+1,y+17)],fill=(14,30,17),width=1)
for y in range(64):
 for x in range(64,128):
  xx=x-64;g=math.sin((xx+2*math.sin(y*.19))*.65)*11+r.randrange(-8,9)
  pix[x,y]=(max(0,int(91+g)),max(0,int(63+g*.8)),max(0,int(35+g*.4)))
for x in (64,84,105,127):d.line((x,0,x,63),fill=(22,21,14),width=2)
d.line((64,2,127,2),fill=(125,101,63),width=2)
d.line((64,61,127,61),fill=(31,27,17),width=3)
im=im.filter(ImageFilter.GaussianBlur(.45));im.save('build/moon-platform-atlas.png')
px=[(a>>3)|((b>>3)<<5)|((c>>3)<<10) for a,b,c in im.get_flattened_data()]
with open('src/moon_platform_textures.h','w') as f:
 f.write('/* Independent mossy platform and timber textures. */\nstatic const uint16_t moon_platform_tex[8192] __attribute__((aligned(4)))={\n')
 for i in range(0,len(px),16):f.write(','.join('0x%04x'%v for v in px[i:i+16])+',\n')
 f.write('};\n')

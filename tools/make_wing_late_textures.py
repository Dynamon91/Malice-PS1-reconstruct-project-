"""Independently authored warning sign and red/orange striated interior."""
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import math,random
r=random.Random(61130);im=Image.new('RGB',(128,64));p=im.load()
for y in range(64):
 for x in range(64):
  n=math.sin(y*.65+x*.18+2*math.sin(x*.15))*18+math.cos(y*1.6-x*.13)*9+r.randrange(-9,10)
  p[x,y]=(max(0,min(255,int(91+n*2.7))),max(0,int(13+n*.5)),max(0,int(7+n*.2)))
d=ImageDraw.Draw(im)
for j in range(11):
 pts=[(x,int(j*6+2*math.sin(x*.12+j))) for x in range(64)]
 d.line(pts,fill=(r.randrange(120,217),r.randrange(22,70),r.randrange(4,17)),width=2)
d.polygon([(65,7),(126,10),(126,50),(66,47)],fill='#819d37',outline='#40550e')
for y in range(13,46,8):d.line((69,y,123,y+2),fill='#758d29',width=1)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',12)
d.text((69,21),'Danger!',font=f,fill='#8b2619',stroke_width=0)
im.save('build/wing-late-atlas.png')
px=[(a>>3)|((b>>3)<<5)|((c>>3)<<10) for a,b,c in im.get_flattened_data()]
with open('src/wing_late_textures.h','w') as f:
 f.write('/* Independent red interior and danger sign texture. */\nstatic const uint16_t wing_late_tex[8192] __attribute__((aligned(4)))={\n')
 for i in range(0,len(px),16):f.write(','.join('0x%04x'%v for v in px[i:i+16])+',\n')
 f.write('};\n')
# Soft cutout dust surface. RGB555 zero pixels are transparent on the GPU;
# stochastic shrinking opaque coverage avoids a square background.
sm=Image.new('RGB',(64,64));pix=sm.load()
for y in range(64):
 for x in range(64):
  dx=(x-32)/31;dy=(y-32)/31
  v=max(0,1-(dx*dx+dy*dy))**1.5
  v*=.72+.28*math.sin(x*.31)*math.cos(y*.25)
  if r.random()<v*.85:
   c=int(34+v*108);pix[x,y]=(int(c*.78),c,int(c*.8))
sm.save('build/wing-dust-atlas.png')
px=[(a>>3)|((b>>3)<<5)|((c>>3)<<10) for a,b,c in sm.get_flattened_data()]
with open('src/wing_late_textures.h','a') as f:
 f.write('static const uint16_t wing_dust_tex[4096] __attribute__((aligned(4)))={\n')
 for i in range(0,len(px),16):f.write(','.join('0x%04x'%v for v in px[i:i+16])+',\n')
 f.write('};\n')

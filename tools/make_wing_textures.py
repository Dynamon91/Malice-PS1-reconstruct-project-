"""Independent native materials and typed pages for the C 6/1/1 tutorial."""
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from pack_texture import write_packed
import numpy as np,math,random
r=random.Random(611);im=Image.new('RGB',(128,128));p=im.load()
for y in range(64):
 for x in range(64):
  n=math.sin(x*.27)*math.sin(y*.32)*9+r.randrange(-6,7)
  p[x,y]=(max(0,int(8+n*.4)),max(0,int(49+n)),max(0,int(28+n*.65)))
  g=math.sin(x*.38+math.sin(y*.11)*1.8)*18+math.sin(x*.83)*8+r.randrange(-9,10)
  p[x+64,y]=(max(0,int(39+g*.53)),max(0,int(78+g*1.1)),max(0,int(19+g*.4)))
  h=math.sin(x*.16+y*.26)*22+r.randrange(-7,8)
  p[x,y+64]=(max(0,min(255,int(153+h))),max(0,int(30+h*.32)),max(0,int(13+h*.2)))
  dx=x-31.5;dy=y-31.5;rr=math.hypot(dx,dy)/31.5
  g=max(0,1-rr);v=math.sin(x*.76+y*.38)*7
  p[x+64,y+64]=(int(255*min(1,g*2.7+.25)),int(232*min(1,g*2.1+.14)),int(90*min(1,g*1.9+.08)))
d=ImageDraw.Draw(im)
for _ in range(100):
 x=r.randrange(64);y=r.randrange(64);d.line((x,y,x+r.randint(-3,4),y-r.randint(1,5)),fill=(r.randrange(7,22),r.randrange(32,75),r.randrange(14,32)))
for _ in range(45):
 x=r.randrange(64);y=r.randrange(64);d.line((x+64,y,x+64+r.randint(-1,2),min(63,y+r.randint(4,17))),fill=(r.randrange(26,79),r.randrange(63,129),r.randrange(12,30)))
for i in range(9):d.line([(4,83+i*3),(25,78+i*3),(59,84+i*3)],fill=(195+i*5,45+i*7,8),width=1)
im.save('build/wing-atlas.png')
pages=[
 ['Hi!','Some quick controls you should','know about for this section...'],
 ['Steer Left and Right using','the analogue stick to avoid','all the beasties and trees...'],
 ['Tap × to jump and make sure to','use the delay as you','crouch before leaping...'],
 ['If you get knocked over','double tap the × button','to get upright again'],
 ['Get upright as quickly as','possible because you\'ll be','more vulnerable whilst down...'],
 ['This section is fast and frantic','but stay focused and you\'ll do fine!']]
def pixels(a):
 q=np.asarray(a,dtype=np.uint16)
 return ((q[:,:,0]>>3)|((q[:,:,1]>>3)<<5)|((q[:,:,2]>>3)<<10)).ravel()
with open('src/wing_textures.h','w') as f:
 f.write('/* Independent C 6/1/1 materials and transcribed tutorial. */\nstatic const uint16_t wing_atlas_tex[16384] __attribute__((aligned(4)))={\n')
 vals=pixels(im)
 for i in range(0,len(vals),16):f.write(','.join(f'0x{x:04x}' for x in vals[i:i+16])+',\n')
 f.write('};\n')
 for j,lines in enumerate(pages):
  a=Image.new('RGB',(256,48));d=ImageDraw.Draw(a)
  for i,line in enumerate(lines):
   size=13
   while size>9:
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',size)
    if d.textlength(line,font=font)<250:break
    size-=1
   d.text((3,i*15),line,font=font,fill='#c5ddec',stroke_width=1,stroke_fill='#29415b')
  write_packed(f,f'wing_dialog{j+1}_tex',pixels(a))

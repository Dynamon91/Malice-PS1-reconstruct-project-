"""Independent C 6/1/5 normal face and Bat materials; no pixel extraction."""
from PIL import Image,ImageDraw
from random import Random
from pathlib import Path
w=256
im=Image.new('RGB',(w,w));p=im.load()
for y in range(w):
 for x in range(w):
  edge=abs(x-128)/128
  p[x,y]=(int(245-25*edge-12*y/256),int(177-35*edge-11*y/256),int(110-24*edge))
d=ImageDraw.Draw(im)
# broad tapered green eyes with eyebrows and dark upper lash, peach cheeks
for x in [80,176]:
 d.polygon([(x-37,101),(x-28,86),(x+18,86),(x+38,103),(x+35,154),(x+24,174),(x-25,171),(x-37,150)],fill='#393321')
 d.polygon([(x-30,104),(x-24,94),(x+18,94),(x+29,106),(x+24,158),(x-22,160),(x-30,148)],fill='#f0e2b9')
 d.ellipse((x-22,96,x+22,164),fill='#567a39')
 d.ellipse((x-15,100,x+15,161),fill='#172923')
 d.ellipse((x-14,99,x-1,120),fill='#e8f4cd')
 d.ellipse((x+5,144,x+13,154),fill='#a0cf81')
 d.line([(x-34,80),(x-5,71),(x+28,76)],fill='#7f2918',width=9)
 d.ellipse((x-24,179,x+24,194),fill='#ef9f69')
d.polygon([(123,148),(112,179),(132,186),(146,173)],fill='#d18c56')
d.arc((111,191,148,214),15,165,fill='#9d4c33',width=5)
# Orange fringe, irregular pointed locks; hand-painted stripes 
d.polygon([(0,0),(255,0),(255,100),(232,82),(214,62),(206,93),(191,83),(178,59),(161,96),(147,67),(134,89),(115,59),(100,87),(78,61),(60,101),(42,71),(23,94),(0,118)],fill='#cf3e0c')
for x in range(10,250,10):
 d.line([(x,0),(max(0,x-6),42+x*7%38)],fill=('#ff801b' if x%30 else '#a92d0a'),width=5)
blink=im.copy();bd=ImageDraw.Draw(blink)
for x in [80,176]:
 bd.rounded_rectangle((x-38,88,x+38,177),radius=15,fill='#e4a36a')
 bd.arc((x-33,107,x+33,153),10,170,fill='#422d21',width=8)
face=im.resize((64,64),Image.Resampling.LANCZOS);blink=blink.resize((64,64),Image.Resampling.LANCZOS)
rng=Random(62023)
wood=Image.new('RGB',(64,64));metal=Image.new('RGB',(64,64))
for y in range(64):
 for x in range(64):
  n=rng.randrange(-13,14); grain=((x*7+(y//7)*3)%17)-8
  wood.putpixel((x,y),(max(0,min(255,154+n+grain*3)),max(0,113+n+grain*2),max(0,46+n+grain)))
  n=rng.randrange(-10,11);metal.putpixel((x,y),(max(0,min(255,169+n)),max(0,172+n),max(0,166+n)))
d=ImageDraw.Draw(metal)
d.rectangle((0,0,63,5),fill='#55575c');d.rectangle((0,58,63,63),fill='#686e73')
d.line((0,6,63,6),fill='#ede7d6',width=2);d.line((0,56,63,56),fill='#cbd3cc',width=2)
for x in [16,48]:
 for y in [17,47]:
  d.ellipse((x-6,y-6,x+6,y+6),fill='#555b61')
  d.ellipse((x-4,y-4,x+4,y+4),fill='#9caaa8')
  d.line((x-2,y-2,x+1,y-3),fill='#dfe6dc',width=2)
with open('src/day_alice_textures.h','w') as f:
 f.write('/* Independently drawn normal face and Bat material studies from C. */\n')
 for name,img in [('day_alice_face',face),('day_alice_blink',blink),('day_bat_wood',wood),('day_bat_metal',metal)]:
  img.save('build/'+name+'.png')
  pix=[(r>>3)|((g>>3)<<5)|((b>>3)<<10) for r,g,b in img.get_flattened_data()]
  f.write(f'static const uint16_t {name}[4096] __attribute__((aligned(4)))={{\n')
  for i in range(0,len(pix),16): f.write(','.join('0x%04x'%v for v in pix[i:i+16])+',\n')
  f.write('};\n')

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
# C 1308/1332/1348: broad silver-blue engraved flank and olive-yellow
# cut end, not a cylindrical bare log. Independent RGB555 material art.
rng=Random(62023)
wood=Image.new('RGB',(64,64));metal=Image.new('RGB',(64,64))
for y in range(64):
 for x in range(64):
  n=rng.randrange(-9,10); grain=((x*7+(y//7)*3)%17)-8
  wood.putpixel((x,y),(max(0,min(255,155+n+grain)),max(0,151+n+grain),max(0,54+n+grain//2)))
  n=rng.randrange(-15,16)
  metal.putpixel((x,y),(max(0,min(255,173+n)),max(0,184+n),max(0,191+n)))
d=ImageDraw.Draw(wood)
d.polygon([(9,1),(54,1),(62,9),(62,54),(54,62),(9,62),(1,54),(1,9)],outline='#514b20',width=4)
d.line([(11,7),(51,7),(57,13),(57,50),(51,56),(12,56),(7,51),(7,13),(11,7)],fill='#d6c16c',width=3)
# Nested irregular cut-end spiral and small grain marks drawn independently.
d.line([(13,17),(25,12),(44,15),(50,26),(47,39),(36,48),(21,43),(16,33),(21,25),(33,22),(41,28),(39,36),(29,38),(25,32),(30,28),(34,31)],fill='#646022',width=3)
d.line([(16,20),(26,16),(42,19),(45,27),(43,38),(36,43),(24,40)],fill='#b9aa50',width=2)
d=ImageDraw.Draw(metal)
d.rectangle((0,0,63,63),outline='#545c63',width=3)
d.line([(4,58),(4,4),(58,4)],fill='#e9e9d8',width=3)
d.line([(58,7),(58,58),(7,58)],fill='#77858d',width=3)
# Large, dark circular stamped/recessed motif: visible at 728, 1308, 1348.
d.ellipse((9,9,55,55),fill='#75848a',outline='#e2e4d8',width=2)
d.ellipse((14,14,50,50),fill='#46545c',outline='#a6babf',width=2)
d.ellipse((21,21,43,43),fill='#2f3940',outline='#c0c6b8',width=2)
d.arc((19,19,45,45),190,345,fill='#536a71',width=3)
d.line([(8,20),(12,11),(20,8)],fill='#ecede0',width=2)
d.line([(43,55),(53,44),(55,36)],fill='#59656c',width=2)
for x,y in [(8,8),(55,8),(8,55),(55,55)]:
 d.ellipse((x-2,y-2,x+2,y+2),fill='#4e585c')
 d.point((x-1,y-1),fill='#e4e6d9')
with open('src/day_alice_textures.h','w') as f:
 f.write('/* Independently drawn normal face and engraved Bat material studies from C. */\n')
 for name,img in [('day_alice_face',face),('day_alice_blink',blink),('day_bat_wood',wood),('day_bat_metal',metal)]:
  img.save('build/'+name+'.png')
  pix=[(r>>3)|((g>>3)<<5)|((b>>3)<<10) for r,g,b in img.getdata()]
  f.write(f'static const uint16_t {name}[4096] __attribute__((aligned(4)))={{\n')
  for i in range(0,len(pix),16): f.write(','.join('0x%04x'%v for v in pix[i:i+16])+',\n')
  f.write('};\n')

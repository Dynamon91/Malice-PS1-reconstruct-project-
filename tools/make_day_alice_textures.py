"""Independent C 6/1/5 normal face and Bat materials; no pixel extraction."""
from PIL import Image,ImageDraw
from random import Random
from pathlib import Path
# C 730s and the independently supplied PS1 stills user-10/user-11:
# golden pale complexion, broad green iris, dark lash, red swept fringe.
# Complete original pixel artwork is unknown; all paths below are new.
w=256
base=Image.new('RGB',(w,w));p=base.load()
for y in range(w):
 for x in range(w):
  edge=abs(x-128)/128
  p[x,y]=(int(248-27*edge-9*y/256),int(205-31*edge-14*y/256),int(139-28*edge-13*y/256))
d=ImageDraw.Draw(base)
# Small warm cheeks, subtle nose plane and restrained mouth.
for x in [80,176]:
 d.ellipse((x-22,176,x+22,190),fill='#efa16b')
d.polygon([(127,146),(116,176),(128,181),(140,176)],fill='#dca16c')
d.line([(116,177),(128,181),(139,176)],fill='#bb8758',width=3)
d.arc((112,195,146,209),9,171,fill='#94563c',width=4)
face=base.copy();blink=base.copy()
fd=ImageDraw.Draw(face);bd=ImageDraw.Draw(blink)
for x in [82,174]:
 # Wide tapered oval: bright green lower iris and near-black pupil.
 edge=[(x-34,110),(x-28,97),(x-11,90),(x+18,94),(x+32,107),(x+31,148),(x+20,166),(x-16,168),(x-31,150)]
 fd.polygon(edge,fill='#262b20')
 fd.polygon([(x-26,112),(x-22,102),(x-7,97),(x+16,100),(x+25,110),(x+23,147),(x+14,160),(x-13,160),(x-23,147)],fill='#f4edcb')
 fd.ellipse((x-22,100,x+22,163),fill='#358d38')
 fd.ellipse((x-18,109,x+18,160),fill='#65b74d')
 fd.ellipse((x-13,104,x+13,151),fill='#132b20')
 fd.ellipse((x-14,103,x-2,121),fill='#fff5d5')
 fd.ellipse((x+5,144,x+13,153),fill='#b5e283')
 fd.line([(x-31,110),(x-26,98),(x-7,91),(x+17,95),(x+30,106)],fill='#241f1a',width=5)
 # Closed lid follows the same eye footprint; preserves the brow and cheeks.
 bd.polygon(edge,fill='#e8af78')
 bd.arc((x-31,113,x+31,151),8,172,fill='#543325',width=6)
 for draw in (fd,bd):
  draw.line([(x-31,85),(x-11,77),(x+14,78),(x+27,83)],fill='#a33b18',width=7)
# Broad individually shaded locks in both expressions, not parallel pinstripes.
for draw in (fd,bd):
 draw.polygon([(0,0),(255,0),(255,122),(239,103),(224,80),(211,99),(197,65),(178,93),(165,70),(155,99),(136,76),(122,89),(109,64),(95,104),(80,76),(68,95),(48,69),(35,103),(16,86),(0,128)],fill='#c93a10')
 for shape,col in [
  ([(6,0),(50,0),(45,64),(28,100),(13,75)],'#ea5413'),
  ([(48,0),(95,0),(92,67),(80,103),(64,78)],'#f15b13'),
  ([(98,0),(139,0),(137,53),(122,87),(111,64)],'#e94b0c'),
  ([(142,0),(184,0),(180,62),(165,96),(156,72)],'#f15b13'),
  ([(188,0),(235,0),(235,68),(221,91),(202,70)],'#e34a10')
 ]:
  draw.polygon(shape,fill=col)
  x=shape[0][0]+10
  draw.line([(x,4),(x+3,31),(x-1,54)],fill='#ff831d',width=7)
face=face.resize((64,64),Image.Resampling.LANCZOS)
blink=blink.resize((64,64),Image.Resampling.LANCZOS)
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

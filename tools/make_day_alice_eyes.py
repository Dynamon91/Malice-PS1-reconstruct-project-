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
 # Source user-10/11 and C730 show broad green irises and
 # a wider rounded angular eye opening. Keep face palette and fringe.
 edge=[(x-35,110),(x-28,98),(x-11,90),(x+18,94),(x+34,108),(x+33,145),(x+21,166),(x-20,168),(x-33,150)]
 fd.polygon(edge,fill='#232b20')
 fd.polygon([(x-26,112),(x-21,102),(x-7,97),(x+15,101),(x+26,111),(x+25,145),(x+15,160),(x-14,160),(x-25,148)],fill='#fff5d5')
 fd.ellipse((x-24,100,x+24,163),fill='#2c8134')
 fd.ellipse((x-20,112,x+20,161),fill='#67bd4d')
 fd.ellipse((x-14,104,x+14,151),fill='#131e17')
 fd.ellipse((x-15,101,x-3,118),fill='#fff7dd')
 fd.ellipse((x+5,142,x+15,153),fill='#c0ef82')
 fd.line([(x-34,110),(x-27,98),(x-9,91),(x+18,95),(x+33,108)],fill='#241f1a',width=5)
 bd.polygon(edge,fill='#e8af78')
 bd.arc((x-33,113,x+33,151),8,172,fill='#543325',width=6)
 for draw in (fd,bd):
  draw.line([(x-34,85),(x-11,78),(x+14,79),(x+31,84)],fill='#a33b18',width=6)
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
# Retain the current Bat materials byte-for-byte, independent of face work.
import re
path=Path('src/day_alice_textures.h')
old=path.read_text()
prefix='/* Independently drawn normal face and engraved Bat material studies from C. */\n'
for name,img in [('day_alice_face',face),('day_alice_blink',blink)]:
 img.save('build/'+name+'.png')
 pix=[(r>>3)|((g>>3)<<5)|((b>>3)<<10) for r,g,b in img.getdata()]
 prefix+=f'static const uint16_t {name}[4096] __attribute__((aligned(4)))={{\n'
 for i in range(0,len(pix),16):prefix+=','.join('0x%04x'%v for v in pix[i:i+16])+',\n'
 prefix+='};\n'
idx=old.index('static const uint16_t day_bat_wood')
path.write_text(prefix+old[idx:])

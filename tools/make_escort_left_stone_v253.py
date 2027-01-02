"""Independently authored dark indigo mottled stone, C1312–1317."""
from pathlib import Path
import math
from PIL import Image
from pack_texture import write_packed
img=Image.new('RGB',(32,64));words=[]
for y in range(64):
 for x in range(32):
  u=x+1.9*math.sin(y*.19);v=y+.9*math.sin(x*.31)
  w=math.sin(u*.39+v*.21)+.65*math.cos(u*.18-v*.32)+.37*math.sin(u*.78+v*.54)
  cloud=max(0,w-.05);gf=math.cos(x*1.41-y*.79)*1.8
  rgb=(max(0,round(10+5*cloud+gf)),round(19+14*cloud+gf),round(42+29*cloud+gf))
  q=tuple(min(31,c>>3) for c in rgb);word=q[0]|(q[1]<<5)|(q[2]<<10);assert 0<word<0x8000
  words.append(word);img.putpixel((x,y),tuple(c*8 for c in q))
with Path('src/escort_left_stone_texture.h').open('w')as f:
 f.write('/* Independently authored dark indigo stone; no captured pixels. */\n');write_packed(f,'escort_left_stone_rle',words)
img.save('build/escort-left-stone-texture.png')

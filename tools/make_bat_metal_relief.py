"""Independent native silver collar relief based on visible PS1 stills."""
from pathlib import Path
from math import hypot,exp,sin,pi
from PIL import Image,ImageDraw
p=Path('src/day_alice_textures.h');s=p.read_text()
im=Image.new('RGB',(64,64))
for y in range(64):
 for x in range(64):
  # Sparse, broad brushed values instead of random high-frequency speckle.
  e=min(x,y,63-x,63-y);r=hypot((x-31)/1.0,(y-31)/.93)
  v=139+22*exp(-((x-14)/15)**2)-15*y/63
  v+=8*sin((y+1.3*sin(x*pi/31))*pi/19)
  if e<3:v-=26
  if 11<r<24:v=93+24*exp(-((r-22)/2)**2)
  if 7<r<=11:v=68
  if r<=7:v=52
  v+=24*exp(-((r-21)/1.4)**2)-13*exp(-((r-16)/2)**2)
  v=max(25,min(220,int(v)));im.putpixel((x,y),(max(0,v-5),v,min(255,v+9)))
d=ImageDraw.Draw(im)
d.line([(4,58),(4,5),(58,5)],fill='#bccbd1',width=2)
d.line([(58,8),(58,58),(8,58)],fill='#596873',width=2)
d.arc((9,9,54,54),185,310,fill='#d6ddd6',width=3)
d.arc((11,11,52,52),12,145,fill='#53616b',width=3)
d.line([(46,23),(42,15),(31,12),(21,17),(17,26),(21,39),(33,43),(42,36),(40,27),(32,24),(26,29),(29,35),(35,34)],fill='#94a4ae',width=2)
for x,y in [(8,8),(55,8),(8,55),(55,55)]:
 d.ellipse((x-2,y-2,x+2,y+2),fill='#56636a');d.point((x-1,y-1),fill='#bfcbcd')
i=s.index('static const uint16_t day_bat_metal');a=s.index('{',i);b=s.index('};',a)
words=[(r>>3)|((g>>3)<<5)|((b>>3)<<10) for r,g,b in im.getdata()]
body='{\n'+''.join(','.join('0x%04x'%v for v in words[i:i+16])+',\n' for i in range(0,len(words),16))
p.write_text(s[:a]+body+s[b:]);Path('build').mkdir(exist_ok=True);im.save('build/bat-metal-relief.png')

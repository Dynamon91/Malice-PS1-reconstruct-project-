"""Independent native 16x32 shaft panel, source direction C730/user-11."""
from pathlib import Path
from math import sin,exp,pi
from PIL import Image
import re
p=Path('src/day_alice_clothing_texture.h');s=p.read_text()
a=s.index('{');b=s.index('};',a)
words=[int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',s[a:b])]
assert len(words)==4096
im=Image.new('RGB',(16,32))
for y in range(32):
 for x in range(16):
  t=y/31
  ridge=exp(-((x-(5+1.1*sin(y*pi/20)))/2.8)**2)
  valley=exp(-((x-(10+1.4*sin(y*pi/22)))/2.3)**2)
  grain=.5+.5*sin((x*2.7+.8*sin(y*pi/13))*pi/9)
  q=.75+.20*ridge-.13*valley+.08*grain
  rgb=(int((119+23*t)*q),int((126+16*t)*q),int((34+11*t)*q))
  im.putpixel((x,y),rgb)
  rr,gg,bb=rgb;words[(y+32)*64+x+48]=(rr>>3)|((gg>>3)<<5)|((bb>>3)<<10)
body='{\n'+''.join(','.join('0x%04x'%v for v in words[i:i+16])+',\n' for i in range(0,len(words),16))
p.write_text(s[:a]+body+s[b:]);Path('build').mkdir(exist_ok=True);im.save('build/bat-olive-shaft.png')

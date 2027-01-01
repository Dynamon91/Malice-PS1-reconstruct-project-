"""Independently authored intermediate eye closure based on C730.2 visual evidence."""
from PIL import Image,ImageDraw
from pathlib import Path
import re
p=Path('src/day_alice_textures.h')
s=p.read_text();i=s.index('day_alice_face');j=s.index('};',i)
words=[int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',s[i:j])]
assert len(words)==4096
img=Image.new('RGB',(64,64));img.putdata([((x&31)*255//31,((x>>5)&31)*255//31,((x>>10)&31)*255//31) for x in words])
up=img.resize((256,256),Image.Resampling.NEAREST);d=ImageDraw.Draw(up);m=Image.new('L',(256,256));md=ImageDraw.Draw(m)
for center,side in [(85,-1),(171,1)]:
 def pts(poly):return [(center+side*round(x*.86),y) for x,y in poly]
 # Lift skin and soft shadow along the upper lid, leaving the green
 # lower eye and the rounded dark pupil edge visible, not a fully shut eye.
 region=pts([(-30,109),(-25,98),(-10,92),(11,92),(27,99),(30,122),(25,141),(10,145),(-15,144),(-27,136)])
 md.polygon(region,fill=255)
 d.polygon(region,fill='#e2ac77')
 d.polygon(pts([(-24,116),(-11,106),(9,108),(24,117),(23,134),(12,141),(-12,140),(-22,133)]),fill='#dca16e')
 d.line(pts([(-25,131),(-16,139),(-4,143),(10,143),(22,135)]),fill='#3c2a20',width=8)
 # dark edge of upper lashes, no second white catchlight.
 d.line(pts([(-19,140),(-5,145),(10,145),(18,140)]),fill='#24231b',width=3)
out=up.resize((64,64),Image.Resampling.LANCZOS)
mm=m.resize((64,64),Image.Resampling.NEAREST)
new=list(words)
for k,(r,g,b) in enumerate(out.getdata()):
 x,y=k%64,k//64
 if 24<=y<=44 and mm.getpixel((x,y)):new[k]=(r>>3)|((g>>3)<<5)|((b>>3)<<10)
# Exact unchanged rows at either seam and most of the eye band.
patch=new[23*64:55*64]
assert len(patch)==2048 and patch[:64]==words[23*64:24*64]
q=Path('src/day_alice_half_lid_texture.h')
q.write_text('/* v225: source-guided half-closed eyes, local rows 23..54 of face. */\nstatic const uint16_t day_alice_half_lid[2048] __attribute__((aligned(4)))={\n'+'\n'.join(','.join('0x%04x'%v for v in patch[k:k+16])+',' for k in range(0,len(patch),16))+'\n};\n')
print('modified local words',sum(a!=b for a,b in zip(words,new)))

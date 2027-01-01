"""Independently authored normal-form green eye detail; preserve exact non-eye atlas words."""
from PIL import Image,ImageDraw
from pathlib import Path
import re,math
path=Path('src/day_alice_textures.h')
s=path.read_text()
a=s.index('day_alice_face');end=s.index('};',a)
words=[int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',s[a:end])]
assert len(words)==4096
img=Image.new('RGB',(64,64))
img.putdata([((x&31)*255//31,((x>>5)&31)*255//31,((x>>10)&31)*255//31) for x in words])
up=img.resize((256,256),Image.Resampling.NEAREST);d=ImageDraw.Draw(up)
mask=Image.new('L',(256,256),0);md=ImageDraw.Draw(mask)
# Work only below fringe, above cheeks. Outer dark lash, angled corners,
# generous deep-green iris and broad near-round white catchlight.
for center,side in [(85,-1),(171,1)]:
 def raw(poly):return [(center+side*x,y) for x,y in poly]
 def pts(poly):return [(center+side*round(x*.86),y) for x,y in poly]
 region=raw([(-31,108),(-29,94),(-11,88),(12,88),(32,100),(35,119),(34,158),(25,179),(-22,180),(-33,165)])
 # Existing pale skin immediately around this region retained.
 md.polygon(region,fill=255)
 d.polygon(region,fill='#e5ae77')
 outer=pts([(-28,111),(-20,99),(-8,94),(11,92),(26,101),(28,121),(25,155),(18,170),(-17,172),(-26,158)])
 d.polygon(outer,fill='#2b2218')
 white=pts([(-22,113),(-16,103),(-4,101),(11,100),(21,107),(22,125),(20,153),(14,167),(-13,167),(-20,155)])
 d.polygon(white,fill='#dce3c7')
 # Large emerald iris; irregular angular edge and darker upper band.
 iris=pts([(-17,113),(-10,104),(1,102),(12,106),(19,116),(19,140),(13,160),(3,168),(-11,165),(-17,155),(-19,137)])
 d.polygon(iris,fill='#1d5631')
 d.polygon(pts([(-14,127),(-9,113),(5,112),(15,121),(16,144),(10,158),(2,165),(-11,159),(-15,146)]),fill='#2e9245')
 d.polygon(pts([(-13,142),(-6,134),(5,135),(14,142),(9,158),(-1,165),(-10,159)]),fill='#46ad53')
 # Broad dark pupil, dark ring and lower green crescent.
 d.ellipse((center-12,112,center+12,150),fill='#071b16')
 d.ellipse((center-9,118,center+10,151),fill='#102119')
 # Large white catchlight and small lower gleam, as observed in the PS1 stills.
 hx=center-side*4
 d.ellipse((hx-7,105,hx+8,122),fill='#fffde8')
 d.ellipse((center+side*6-3,148,center+side*6+3,155),fill='#c5f5ba')
 # A darker sculpted upper lid and a fine warm lower lash.
 d.line(pts([(-25,110),(-18,99),(-8,94),(11,93),(24,101)]),fill='#2c241a',width=5)
 d.line(pts([(-17,172),(18,171)]),fill='#6b3b27',width=5)
out=up.resize((64,64),Image.Resampling.LANCZOS)
m=mask.resize((64,64),Image.Resampling.NEAREST)
new=list(words)
for i,(r,g,b) in enumerate(out.getdata()):
 x,y=i%64,i//64
 if m.getpixel((x,y)) and 22<=y<=45:new[i]=(r>>3)|((g>>3)<<5)|((b>>3)<<10)
start=s.index('{',a)+1
s=s[:start]+'\n'+'\n'.join(','.join('0x%04x'%v for v in new[i:i+16])+',' for i in range(0,4096,16))+'\n'+s[end:]
path.write_text(s)

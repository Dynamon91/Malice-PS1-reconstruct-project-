"""Independent native warning plank from source C240.
Preserve existing tunnel tile and dust exactly, author new red lettering."""
from pathlib import Path
import math,random,re,numpy as np
from PIL import Image,ImageDraw
from pack_texture import write_packed
p=Path('src/wing_late_textures.h');s=p.read_text();i=s.index('static const uint16_t wing_late_tex_rle');j=s.index('};',i)+2
encoded=[int(x,16) for x in re.findall(r'0x[0-9a-fA-F]+',s[i:j])]
out=[];k=0
while k<len(encoded):
 x=encoded[k];k+=1;n=x&0x7fff
 if x&0x8000:out.extend([encoded[k]]*n);k+=1
 else:out.extend(encoded[k:k+n]);k+=n
assert len(out)==8192
a=np.array(out,np.uint16).reshape(64,128);before=a[:,:64].copy()
rng=random.Random(61140);im=Image.new('RGB',(64,64));pix=im.load()
for y in range(64):
 for x in range(64):
  # Irregular plank edge, olive top fading to bright yellow-green.
  if x<2+(y%9==0) or x>61-(y%7==0) or y<6+((x*3)%11)//5 or y>58-((x*7)%9)//4:continue
  top=max(0,1-(y-6)/43);grain=math.sin(y*.6+x*.16)*7+rng.uniform(-5,5)
  R=round(85+143*(1-top)+grain);G=round(125+112*(1-top)+grain);B=round(8+6*(1-top)+grain*.3)
  pix[x,y]=(max(8,min(255,R)),max(0,min(255,G)),max(0,min(255,B)))
# Authored narrow uneven bitmap glyphs; no source-pixel extraction.
glyph={
'D':["11110","11001","11001","11001","11001","11001","11110"],
'a':["00000","01110","00001","01111","10011","10011","01101"],
'n':["00000","11010","10101","10001","10001","10001","10001"],
'g':["00000","01111","10011","10011","01111","00001","01110"],
'e':["00000","01110","10001","11111","10000","10001","01110"],
'r':["00000","10110","11001","10000","10000","10000","10000"],
'!':["1","1","1","1","1","0","1"]}
text=Image.new('1',(41,10));d=ImageDraw.Draw(text);x=0
for k,ch in enumerate("Danger!"):
 base=k%2
 for y,row in enumerate(glyph[ch]):
  for dx,v in enumerate(row):
   if v=='1':d.point((x+dx,y+base),fill=1)
 x+=len(glyph[ch][0])+1
text=text.crop(text.getbbox()).resize((54,20),Image.Resampling.NEAREST)
im.paste((139,25,11),(5,23,59,43),text)
# Narrow subtle edge and scratch, stay legible.
d=ImageDraw.Draw(im);d.line((3,54,60,55),fill=(160,164,9),width=1)
q=np.array(im,dtype=np.uint16)
a[:,64:]=(q[:,:,0]>>3)|((q[:,:,1]>>3)<<5)|((q[:,:,2]>>3)<<10)
assert np.array_equal(a[:,:64],before)
with p.open('w') as f:
 f.write('/* Independent tunnel and warning plank textures; original local dust unchanged. */\n')
 write_packed(f,'wing_late_tex_rle',a.ravel());f.write('\n\n'+s[j:].lstrip('\n'))
im.save('build/wing-sign.png')

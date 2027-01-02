"""Independent native RGB555 foliage, teal bark, blue carved stone and moss, and retyped source caption."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from pack_texture import write_packed
import math,random
r=random.Random(61336)
im=Image.new('RGB',(128,64));p=im.load()
for y in range(64):
 for x in range(128):
  i=x//32;u=x%32;v=math.sin(u*.39+1.6*math.sin(y*.09))+math.sin(u*.15+y*.19);n=r.randrange(-6,7)
  if i==0: rgb=(10+int(v*4)+n,42+int(v*13)+n,18+int(v*5)+n)
  elif i==1:
   w=math.sin(u*.30+1.8*math.sin(y*.12))
   rgb=(21+int(w*8)+n,92+int(w*21)+n,92+int(w*17)+n)
  elif i==2:
   w=math.sin(u*.76+2.2*math.sin(y*.12))+math.sin(u*.37-y*.15)
   band=1 if y in (0,1,11,12,31,32,51,52,62,63) else 0
   rgb=(19+int(w*9)+n+band*14,49+int(w*14)+n+band*19,93+int(w*23)+n+band*30)
  else: rgb=(15+int(v*7)+n,65+int(v*17)+n,21+int(v*6)+n)
  p[x,y]=tuple(max(0,min(255,c)) for c in rgb)
d=ImageDraw.Draw(im)
for _ in range(150):
 x=r.randrange(32);y=r.randrange(64);d.line((x,y,max(0,min(31,x+r.randrange(-2,3))),max(0,y-r.randrange(1,5))),fill=(r.randrange(7,22),r.randrange(25,65),r.randrange(9,28)))
for _ in range(90):
 x=r.randrange(96,128);y=r.randrange(64);d.line((x,y,max(96,min(127,x+r.randrange(-3,4))),max(0,y-r.randrange(1,6))),fill=(r.randrange(9,39),r.randrange(53,110),r.randrange(9,28)))
# C1341–1345 source: irregular narrow blue-white storybook letters,
# three lines occupying nearly the full width of the screen. Reuse
# the independently authored stroke alphabet from the witch caption.
import numpy as np
import make_witch_font as font
font.GLYPHS.update({'P':(8,'0,1 3,2 2,8 3,12 2,15;3,2 6,1 7,3 7,6 5,8 3,8;0,15 4,14')})
lines=['Help me get back to nest! Protect','me from evil mushroom spiders and','I will give you gift!']
widths=[248,255,164]
def line(s,target):
 canvas=Image.new('RGB',(480,18));x=0
 for ch in s:
  if ch==' ':x+=6;continue
  im,adv=font.glyph(ch);prev=canvas.crop((x,0,x+im.width,18))
  canvas.paste(Image.fromarray(np.maximum(np.asarray(im),np.asarray(prev))),(x,0));x+=adv+1
 box=canvas.getbbox();assert box
 return canvas.crop((box[0],0,box[2],18)).resize((target,16),Image.Resampling.BOX)
page=Image.new('RGB',(256,48))
for j,line_text in enumerate(lines):page.paste(line(line_text,widths[j]),(0,j*16))
def words(a):return [(r>>3)|((g>>3)<<5)|((b>>3)<<10) for r,g,b in a.get_flattened_data()]
with open('src/escort_textures.h','w') as f:
 f.write('/* Independent RGB555 materials and transcribed C 1344s caption; no source-frame pixels. */\n')
 write_packed(f,'escort_atlas_rle',words(im));write_packed(f,'escort_dialog_rle',words(page))
im.save('build/escort-atlas.png');page.save('build/escort-caption.png')

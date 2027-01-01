"""Independent authored storybook glyphs for the observed C 602–605 invitation."""
from pathlib import Path
from PIL import Image
import numpy as np
from pack_texture import write_packed
import make_witch_font as font
lines=['Hey, Alice! Jump up here to catch','a ride...']
widths=[255,60]
def line(s,target):
 canvas=Image.new('RGB',(400,18));x=0
 for ch in s:
  if ch==' ':x+=6;continue
  im,adv=font.glyph(ch)
  p=canvas.crop((x,0,x+im.width,18))
  canvas.paste(Image.fromarray(np.maximum(np.asarray(im),np.asarray(p))),(x,0))
  x+=adv+1
 box=canvas.getbbox();assert box
 canvas=canvas.crop((box[0],0,box[2],18))
 return canvas.resize((target,18),Image.Resampling.BOX)
out=Image.new('RGB',(256,48))
for j,s in enumerate(lines):out.paste(line(s,widths[j]),(0,4+j*22))
arr=np.asarray(out,dtype=np.uint16)
words=(arr[:,:,0]>>3)|((arr[:,:,1]>>3)<<5)|((arr[:,:,2]>>3)<<10)
with Path('src/day_ride_font.h').open('w') as f:
 f.write('/* Independent authored storybook C ride invitation, not source pixels. */\n')
 write_packed(f,'day_ride_font_tex',words.ravel())
Path('build').mkdir(exist_ok=True)
out.save('build/day-ride-font.png')

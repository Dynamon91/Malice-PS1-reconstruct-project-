"""Independent native handwritten riddle captions based on C542-549.
No reference pixels copied. Reuses authored witch-style glyph strokes."""
from pathlib import Path
from PIL import Image
import numpy as np
from pack_texture import write_packed
import make_witch_font as font
font.GLYPHS['R']=(9,'0,1 3,2 2,7 3,11 2,15;3,2 6,1 8,4 7,7 3,8;3,8 5,10 8,15;0,15 4,14')
font.GLYPHS['B']=(8,'0,1 3,2 2,7 3,11 2,15;3,2 6,1 7,4 6,7 3,8;3,8 6,8 7,10 7,13 5,15 2,15;0,15 3,14')
pages=[["Riddle me this..? I smells a rat","I sniffs me a girl,","I sniffs me a cat?"],["By my rattling beetle'd bones,","She will not have my magic","Moonstones"]]
widths=[(254,145,148),(236,220,106)]
def line(s,target):
 canvas=Image.new('RGB',(400,18));x=0
 for ch in s:
  if ch==' ':x+=6;continue
  im,adv=font.glyph(ch)
  # Retain exact authored strokes, transparent black.
  p=canvas.crop((x,0,x+im.width,18))
  canvas.paste(Image.fromarray(np.maximum(np.asarray(im),np.asarray(p))), (x,0))
  x+=adv+1
 box=canvas.getbbox();assert box
 canvas=canvas.crop((box[0],0,box[2],18))
 return canvas.resize((target,16),Image.Resampling.BOX)
with Path('src/day_riddle_font.h').open('w') as f:
 f.write('/* Independent generated handwritten PS1 riddle captions. */\n')
 f.write('static const unsigned short day_riddle_widths[2][3]={{254,145,148},{236,220,106}};\n')
 for j,page in enumerate(pages):
  out=Image.new('RGB',(256,48))
  for i,s in enumerate(page):out.paste(line(s,widths[j][i]),(0,16*i))
  a=np.asarray(out,dtype=np.uint16)
  w=(a[:,:,0]>>3)|((a[:,:,1]>>3)<<5)|((a[:,:,2]>>3)<<10)
  write_packed(f,f'day_riddle_{j+1}_tex',w.ravel())
  out.save(f'build/day-riddle-font-{j+1}.png')

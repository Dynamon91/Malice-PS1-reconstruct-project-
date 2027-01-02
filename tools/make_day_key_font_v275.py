"""Independent authored glyphs for documented C696–698 key message."""
from pathlib import Path
from PIL import Image
import numpy as np
from pack_texture import write_packed
import make_witch_font as font
text='This key looks like one of many....?'
canvas=Image.new('RGB',(480,18));x=0
for ch in text:
 if ch==' ':x+=6;continue
 im,adv=font.glyph(ch);p=canvas.crop((x,0,x+im.width,18))
 canvas.paste(Image.fromarray(np.maximum(np.asarray(im),np.asarray(p))),(x,0));x+=adv+1
box=canvas.getbbox();assert box
canvas=canvas.crop((box[0],0,box[2],18))
out=Image.new('RGB',(256,48));out.paste(canvas.resize((256,22),Image.Resampling.BOX),(0,3))
arr=np.asarray(out,dtype=np.uint16)
words=(arr[:,:,0]>>3)|((arr[:,:,1]>>3)<<5)|((arr[:,:,2]>>3)<<10)
with Path('src/day_key_font.h').open('w') as f:
 f.write('/* Independent hand-authored key caption, C696–698. No source pixels. */\n')
 write_packed(f,'day_key_font_tex',words.ravel())
Path('build').mkdir(exist_ok=True);out.save('build/day-key-font.png')

"""Independent authored PS1 tutorial lettering. Source C174–200;
text follows previously transcribed pages, no source pixels copied."""
from pathlib import Path
from PIL import Image
import numpy as np
from pack_texture import write_packed
import make_witch_font as font
font.GLYPHS.update({
'R':(9,'0,1 3,2 2,7 3,11 2,15;3,2 6,1 8,4 7,7 3,8;3,8 5,10 8,15;0,15 4,14'),
'B':(8,'0,1 3,2 2,7 3,11 2,15;3,2 6,1 7,4 6,7 3,8;3,8 6,8 7,10 7,13 5,15 2,15;0,15 3,14'),
'G':(8,'7,3 5,1 2,2 1,7 1,12 3,15 6,14 7,10 4,10'),
'P':(8,'0,1 3,2 2,8 3,12 2,15;3,2 6,1 7,3 7,6 5,8 3,8;0,15 4,14'),
'×':(9,'1,4 7,13;7,4 1,13')})
pages=[
 ['Hi!','Some quick controls you should','know about for this section...'],
 ['Steer Left and Right using','the analogue stick to avoid','all the beasties and trees...'],
 ['Tap × to jump and make sure to','use the delay as you','crouch before leaping...'],
 ['If you get knocked over','double tap the × button','to get upright again'],
 ['Get upright as quickly as',"possible because you'll be",'more vulnerable whilst down...'],
 ['This section is fast and frantic',"but stay focused and you'll do fine!",'']]
# Estimate line widths from the observed PS1 320-pixel frame and retain
# consistent 16-pixel rows. Long lines fit the native 256-pixel texture.
widths=[(27,235,222),(197,196,205),(250,160,181),(180,180,158),(190,195,244),(239,256,0)]
def line(s,target):
 canvas=Image.new('RGB',(480,18));x=0
 for ch in s:
  if ch==' ':x+=6;continue
  im,adv=font.glyph(ch);p=canvas.crop((x,0,x+im.width,18))
  canvas.paste(Image.fromarray(np.maximum(np.asarray(im),np.asarray(p))), (x,0));x+=adv+1
 box=canvas.getbbox();assert box
 return canvas.crop((box[0],0,box[2],18)).resize((target,16),Image.Resampling.BOX)
with Path('src/wing_dialog_font.h').open('w') as f:
 f.write('/* Independent generated handwritten PS1 tutorial captions. */\n')
 f.write('static const unsigned short wing_text_widths[6][3]={'+','.join('{'+','.join(map(str,w))+'}' for w in widths)+'};\n')
 for j,page in enumerate(pages):
  out=Image.new('RGB',(256,48))
  for i,s in enumerate(page):
   if s:out.paste(line(s,widths[j][i]),(0,16*i))
  a=np.asarray(out,dtype=np.uint16)
  w=(a[:,:,0]>>3)|((a[:,:,1]>>3)<<5)|((a[:,:,2]>>3)<<10)
  write_packed(f,f'wing_handwritten_{j+1}_tex',w.ravel());out.save(f'build/wing-handwritten-{j+1}.png')

"""Independently authored source-guided moss/earth patches C727.5–729.5.
Transparent outside the irregular edge; no source image pixels."""
from pathlib import Path
import math,random
from PIL import Image,ImageDraw
from pack_indexed import write_indexed
rng=random.Random(7285)
img=Image.new('RGB',(64,32),(0,0,0))
for tile in range(2):
 im=Image.new('RGB',(32,32),(0,0,0))
 for y in range(32):
  for x in range(32):
   u=(x-15.5)/14.6;v=(y-15.5)/12.6
   a=math.atan2(v,u);d=math.hypot(u,v)
   edge=1+.09*math.sin(5*a+.8)+.065*math.cos(9*a-.3)+.04*math.sin(13*a) if tile==0 else .9+.20*math.cos(4*a+.24)+.07*math.sin(7*a)
   if d>edge:continue
   core=max(0,min(1,(edge-d)/.22))
   pattern=math.sin(x*.48+y*.27)+.56*math.cos(x*.17-y*.52)+.23*math.sin(x*1.12+y*.83)
   groove=max(0,math.sin(x*.21-y*.4+1.4)-.4)
   if tile==0:
    rgb=(round(46+49*core+11*pattern-8*groove),round(61+65*core+13*pattern-9*groove),round(21+28*core+6*pattern-4*groove))
   else:
    rgb=(round(13+16*core+5*pattern),round(48+75*core+11*pattern),round(42+54*core+10*pattern))
   im.putpixel((x,y),tuple(max(0,min(255,q))for q in rgb))
 # Radial short folded leaf tips grow from the irregular rim towards the patch
 # and surrounding grass. Deterministic shapes, no repeated square outline.
 d=ImageDraw.Draw(im)
 for k in range(22 if tile==0 else 17):
  a=k*math.tau/(22 if tile==0 else 17)+rng.uniform(-.10,.10)
  f=1 if tile==0 else .87+.15*math.cos(4*a+.24)
  cx=15.5+math.cos(a)*rng.uniform(10.3,13.8)*f;cy=15.5+math.sin(a)*rng.uniform(9.2,12.0)*f
  vx=math.cos(a+rng.uniform(-.7,.7));vy=math.sin(a+rng.uniform(-.7,.7));L=rng.uniform(2.5,5.5);w=rng.uniform(1,1.8)
  p=(round(cx-vy*w),round(cy+vx*w));q=(round(cx+vy*w),round(cy-vx*w));tip=(round(cx+vx*L),round(cy+vy*L))
  col=(rng.randrange(7,22),rng.randrange(37,76),rng.randrange(21,46))
  d.polygon([p,q,tip],fill=col);d.line([(round(cx),round(cy)),tip],fill=(18,87,56),width=1)
 img.paste(im,(tile*32,0))
words=[]
for rr,g,b in img.get_flattened_data():
 w=(rr>>3)|((g>>3)<<5)|((b>>3)<<10)
 if (rr or g or b) and not w:w=0x8000
 words.append(w)
# Keep only 15-bit exact quantization; palette size capped by quantizing
# the already independently authored RGB555 skin to an even RGB555 grid if needed.
if len(set(words))>256:
 words=[0 if w==0 else ((w&0x7bde)|0x0001) for w in words]
assert len(set(words))<=256,len(set(words))
with Path('src/day_terrace_patch_texture.h').open('w')as f:
 f.write('/* Independent RGB555 terrace soil/moss material, transparent exterior. */\n');write_indexed(f,'day_terrace_patches',words)
img.save('build/day-terrace-patches.png')
print('palette',len(set(words)),'transparent',words.count(0))

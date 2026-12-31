"""Independent native threshold slab and blue block masonry RGB555 materials."""
import math
from PIL import Image
from pack_texture import write_packed
im=Image.new('RGB',(64,64));words=[]
def clamp(x,a,b):return max(a,min(b,x))
def slab(x,y):
 # One large worn irregular slate slab per 120-unit floor cell.
 # Seams are opaque very dark rather than transparent.
 d=min(x,31-x,y/2,31.5-y/2)
 shape=d-.7*math.sin(y*.19)-.65*math.cos(x*.46)
 bevel=clamp((shape-1.0)/5.5,0,1)
 patch=math.sin(x*.31+y*.15)+.6*math.cos(x*.48-y*.11)+.4*math.sin((x//3)*.8+(y//4)*.7)
 center=(.5+.5*math.sin(x*.071+y*.044+1.1))
 glow=bevel*(.36+.55*center)+.08*patch*bevel
 moss=max(0,math.sin(x*.13+y*.08+2.7)+.42*math.cos(y*.25-x*.3)-.8)*bevel
 r=6+round(glow*80-moss*16)
 g=13+round(glow*98+moss*8)
 b=27+round(glow*126-moss*28)
 return r,g,b
def block(x,y):
 # Broad irregular convex masonry blocks with horizontal joints;
 # alternate two offset block rows, much wider than old flutes.
 row=y//32;v=y%32;u=(x+(8 if row else 0))%32
 du=min(u,31-u);dv=min(v,31-v)
 m=min(du,dv)-.65*math.sin(x*.21+y*.17)
 bevel=clamp((m-.65)/6.0,0,1)
 dome=clamp((min(du,dv)+2)/16,0,1)
 shade=bevel*(.6+.32*dome)+.08*math.sin(x*.4-y*.14)*bevel
 top=max(0,1-v/11)*bevel
 return round(3+18*shade+9*top),round(9+51*shade+14*top),round(24+103*shade+22*top)
for y in range(64):
 for X in range(64):
  x=X%32;rgb=slab(x,y) if X<32 else block(x,y)
  r,g,b=[clamp(int(q),0,255) for q in rgb]
  w=(r>>3)|((g>>3)<<5)|((b>>3)<<10);assert w and w<0x8000
  words.append(w);im.putpixel((X,y),tuple(((w>>s)&31)*8 for s in (0,5,10)))
with open('src/escort_stone_texture.h','w') as f:
 f.write('/* Independent RGB555 worn slab and blue masonry material; no captured pixels. */\n')
 write_packed(f,'escort_stone_rle',words)
im.save('build/escort-stone-texture.png')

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
 # C1400 and C1405: large uneven blue-green slate blocks, thick
 # rounded irregular seams and broad patches reflecting the local light.
 # Shared UV tile is original raster, not footage pixels.
 row=y//32;v=y%32;u=(x+(7 if row else 0))%32
 du=min(u,31-u);dv=min(v,31-v)
 # Uneven chipped edges, not a regular brick grid.
 dx=du-1.6*math.sin(v*.19+row*2.6)-.9*math.sin(v*.43+1.1)
 dy=dv-1.3*math.sin(u*.22+row*.8)-.7*math.sin(u*.48)
 m=min(dx,dy)
 bevel=clamp((m-.45)/6.7,0,1)
 dome=clamp((min(dx,dy)+2)/16,0,1)
 patch=math.sin(u*.24+v*.12+row*1.6)+.6*math.cos(u*.18-v*.32+2.6)+.28*math.sin(u*.73+v*.41)
 glow=bevel*clamp(.50+.29*dome+.15*patch,0,1)
 rim=max(0,1-(v+1.2*math.sin(u*.21))/12)*bevel
 cool=max(0,math.sin(u*.13-v*.11+row+1.8))*.5*glow
 return round(3+16*glow+10*rim+3*cool),round(6+48*glow+15*rim+18*cool),round(20+92*glow+18*rim-12*cool)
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

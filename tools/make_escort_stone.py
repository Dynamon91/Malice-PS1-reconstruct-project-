"""Independent native threshold slab and blue block masonry RGB555 materials."""
import math
from PIL import Image
from pack_texture import write_packed
im=Image.new('RGB',(64,64));words=[]
def clamp(x,a,b):return max(a,min(b,x))
def slab(x,y):
 # C1400/1405: rounded irregular deep-blue plates, asymmetric
 # surfaces with a subdued cool sheen and softer moss/worn pockets.
 # Independent RGB555 art; silhouettes of the traversable cells unchanged.
 u=x-15.5;v=y*.5-15.75
 left=x-1.6*math.sin(y*.12+1.0)-.7*math.sin(y*.28)
 right=31-x-1.3*math.sin(y*.14+3.1)
 near=y*.5-1.2*math.sin(x*.31+1.3)
 far=31.5-y*.5-1.1*math.sin(x*.35+.6)
 m=min(left,right,near,far)
 shoulder=clamp((m-.45)/6.7,0,1)
 patch=math.sin(x*.22+y*.12+2.7)+.62*math.cos(x*.41-y*.13)+.35*math.sin(x*.71+y*.29)
 dome=clamp(1-(u*u*.90+v*v*1.04)/500,0,1)
 glow=shoulder*clamp(.24+.54*dome+.10*patch,0,1)
 streak=max(0,math.sin(x*.17-y*.10+1.3)-.35)*shoulder*.45
 moss=max(0,math.sin(x*.13+y*.08+2.7)+.42*math.cos(y*.25-x*.3)-.85)*shoulder
 return (round(4+42*glow+10*streak-11*moss),round(9+67*glow+14*streak+8*moss),round(24+115*glow+16*streak-19*moss))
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

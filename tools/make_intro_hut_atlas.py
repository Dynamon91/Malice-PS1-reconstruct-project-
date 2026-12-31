"""Generate independent native 16-bit wall, arch and roof material.
Manually selected late PS1 reference C542/548 palette cues only.
No source frame pixels are copied or embedded."""
from pathlib import Path
import math
from pack_indexed import write_indexed
tiles=[]
for y in range(64):
 for x in range(64):
  t,u=x//16,x%16
  wob=math.sin(u*.39+y*.18)*1.25+math.sin(u*.9-y*.31)*.8
  if t==0:
   # Heat-lit horizontal irregular ochre/red bands on the right.
   p=(y+int(wob))%13; band=max(0,1-abs(p-6)/5.5)
   c=(120+95*band,24+75*band,8+14*band)
   if p<2:c=(79,20,9)
   m=.85+.12*math.sin(u*.36+y*.21)+.05*math.cos(u*.9-y*.6)
  elif t==1:
   # Rubbed slate/blue-green horizontal panels under the left eave.
   p=(y+int(wob))%15;band=max(0,1-abs(p-7)/6)
   c=(45+70*band,55+83*band,49+81*band)
   if p<2:c=(27,29,25)
   m=.80+.15*math.sin(u*.43+y*.14)+.08*math.sin(u*1.6+y*.42)
  elif t==2:
   # Broad uneven wooden shingle rows, dark joints and amber edges.
   p=(y+int(wob))%10; seam=(u+(y//10)*7)%8
   c=(68,38,19) if p<2 or seam==0 else (110+4*p,62+3*p,24+p)
   if p==9:c=(171,103,36)
   m=.72+.13*math.cos(u*.4+y*.21)+.08*math.cos(u*1.2+y*.36)
  else:
   # Warm mottled curved arch blocks.
   p=(y+int(wob))%13
   c=(153,53,14) if p<2 else (170+27*math.sin(p*.51),76+28*math.sin(p*.38),30+9*math.sin(p*.52))
   m=.80+.13*math.cos(u*.39+y*.21)+.09*math.sin(u*.94-y*.7)
  r,g,b=[max(1,min(31,int(q*m/8+.5))) for q in c]
  # Quantize to a small deterministic exact native palette.
  r=max(1,(r//2)*2);g=max(1,(g//2)*2);b=max(1,(b//2)*2)
  tiles.append(r|(g<<5)|(b<<10))
assert len(set(tiles))<=256
with Path('src/day_intro_hut_texture.h').open('w') as f:
 f.write('/* Independent generated RGB555 cutscene hut material. */\n');write_indexed(f,'day_intro_hut_atlas',tiles)

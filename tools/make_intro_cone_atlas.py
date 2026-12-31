"""Independent native rough gold/olive cone material, C542/548 palette cues.
No source frame pixels are copied."""
from pathlib import Path
import math
from pack_indexed import write_indexed
words=[]
for y in range(64):
 for x in range(32):
  t=y/63
  # Fine mottling over wide variations, darker weathered green footing.
  grain=math.sin(x*.71+y*.58)*.06+math.sin(x*.31-y*.23)*.10+math.sin(x*2.7+y*1.83)*.04
  shade=.88+grain
  if t<.69:
   base=(225-24*t,211-22*t,77-11*t)
  else:
   v=min(1,(t-.69)/.31)
   base=(208*(1-v)+67*v,199*(1-v)+102*v,68*(1-v)+23*v)
  z=[max(1,min(31,int(q*shade/8+.5))) for q in base]
  z=[max(1,(q//2)*2) for q in z]
  words.append(z[0]|z[1]<<5|z[2]<<10)
assert len(set(words))<=256
with Path('src/day_intro_cone_texture.h').open('w') as f:
 f.write('/* Independent generated RGB555 cutscene cone material. */\n');write_indexed(f,'day_intro_cone_atlas',words)

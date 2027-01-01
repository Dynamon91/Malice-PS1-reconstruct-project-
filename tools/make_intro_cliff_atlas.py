"""Independent native warm cliff strata/grass rim, C542/548 palette cues."""
from pathlib import Path
import math
from pack_indexed import write_indexed
words=[]
for y in range(64):
 for x in range(32):
  edge=6+2.7*math.sin(x*.45)+1.4*math.cos(x*.91)
  if y<edge:
   c=(6,76+18*math.sin(x*.65+y*.35),13)
  else:
   n=.29*math.sin(y*.30+math.sin(x*.28)*.65)+.10*math.sin(x*.39+y*.18)+.05*math.sin(x*1.5+y*.92)
   fade=max(0,min(1,(y-48)/15))
   c0=(86*(1+n),47*(1+n),23*(1+n))
   c=tuple((1-fade)*v+fade*g for v,g in zip(c0,(7,24,46)))
  z=[max(1,min(31,int(q/8+.5))) for q in c];z=[max(1,(q//2)*2) for q in z]
  words.append(z[0]|z[1]<<5|z[2]<<10)
assert len(set(words))<=256
with Path('src/day_intro_cliff_texture.h').open('w') as f:
 f.write('/* Independent generated RGB555 cutscene cliff material. */\n');write_indexed(f,'day_intro_cliff_atlas',words)

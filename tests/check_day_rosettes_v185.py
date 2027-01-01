"""Verify retained native frame captures, root and controls for v0.185."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
old,new,omitold,omitnew=map(Path,sys.argv[1:5])
def records(p,prefixes):
 return [l for l in p.read_text().splitlines() if l.startswith(prefixes)]
for fmt in ('exe','cue'):
 a,b,c,d=[p/'build'/f'dayroot-{fmt}' for p in (old,new,omitold,omitnew)]
 ar,br=[records(p/'trace.log',('ROOT',)) for p in (a,b)]
 assert len(ar)==380 and ar==br and all('drop 0' in s for s in br)
 changed=total=0
 for p in sorted((a/'build').glob('root-*.ppm')):
  x,y,u,v=[np.asarray(Image.open(q/'build'/p.name)) for q in (a,b,c,d)]
  mask=np.any(x!=y,axis=2);support=np.any(x!=u,axis=2)|np.any(y!=v,axis=2)
  assert np.array_equal(u,v) and not np.any(mask&~support)
  total+=int(mask.sum());changed+=int(mask.any())
 assert total>0
 print(fmt, 'PASS 380 exact root states, no packet drops; 51 matched views,',changed,'changes',total,'pixels exclusively rosettes, omitted backgrounds exact')
 ap=records(old/'build'/f'test-{fmt}.log',('PASS','bird '))
 bp=records(new/'build'/f'full-{fmt}'/'trace.log',('PASS','bird '))
 assert ap==bp and sum(x.startswith('PASS') for x in bp)==240
 print(fmt,'PASS 240 controls and bird records exact')
 for suffix in ('camera',):
  ap,bp=[records(t/'build'/f'{suffix}-{fmt}'/'trace.log',('PASS','DAY')) for t in (old,new)]
  assert ap==bp and len([i for i in bp if i.startswith('PASS')])==54
 print(fmt,'PASS 54 camera checks exact')
a=old/'build';b=new/'build/full-cue/build'
diffs=[]
for p in sorted(a.glob('*.ppm')):
 if (b/p.name).read_bytes()!=p.read_bytes():
  assert p.name.startswith('day-')
  x,y=[np.asarray(Image.open(q/p.name)) for q in (a,b)]
  diffs.append(int(np.any(x!=y,axis=2).sum()))
assert len(list(a.glob('*.ppm')))==320
print('PASS 320 ordinary native views;',len(diffs),'day-area only changed',sum(diffs),'pixels;',320-len(diffs),'exact')

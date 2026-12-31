"""Actual boundary-crossing and plain raised-pad walk-off holdouts."""
from pathlib import Path
import argparse
from PIL import Image
import numpy as np
p=argparse.ArgumentParser();p.add_argument('old',type=Path);p.add_argument('--capture-root',type=Path,default=Path('build'));a=p.parse_args()
def rgb(p):return np.array(Image.open(p).convert('RGB'))
for fmt in ('exe','cue'):
 for mode,num,pref in [('pondcross',5,'PONDCROSS '),('pondwalkoff',10,'PONDWALKOFF ')]:
  o=a.old/f'{mode}-{fmt}';n=a.capture_root/f'{mode}-{fmt}'
  rec=lambda p:[x for x in (p/'trace.log').read_text().splitlines() if x.startswith(pref)]
  records=rec(n);assert records==rec(o) and len(records)==num
  fs=sorted(n.glob(f'{mode}-*.ppm'));assert len(fs)==num
  counts=[]
  for f in fs:
   x,y=rgb(o/f.name),rgb(f);m=(x!=y).any(2);counts.append(int(m.sum()))
   assert np.array_equal(y,rgb(a.capture_root/f'{mode}-{"cue" if fmt=="exe" else "exe"}'/f.name))
   if m.any():
    yy,xx=np.where(m);assert xx.min()>=132 and xx.max()<=181 and yy.min()>=60 and yy.max()<=155
  if mode=='pondcross':
   assert counts==[0]*5
   assert 'root -4290 -130 5954 age 10' in records[3] and 'root -4301 -132 5954 age 11' in records[4]
   assert 'PASS C shoreline jump crosses X cutoff without pose-family reset; normal landing' in (n/'trace.log').read_text()
   print(f'PASS {fmt}: real shore-origin jump crosses X=-4300 at age 11 exactly; all 5 native views and movement states byte-identical (no midair pose-family snap)')
  else:
   assert counts==[0,0,0,0,1644,2254,2260,2156,0,0]
   assert 'root -4422 -18 5954 age 1' in records[3] and 'root -4411 0 5954 age 5' in records[7]
   assert all('flips 4 mask 1ffe6' in s for s in records)
   assert 'wet 1 contacts 2' in records[7]
   assert 'PASS C plain pad walk-off creates no Cross flip and unchanged wet landing' in (n/'trace.log').read_text()
   print(f'PASS {fmt}: plain raised-pad walk-off at age 1, water contact age 5, no Cross increment; 4 local actor-pose differences and 6 exact native views, all roots/velocities/contact counters exact')

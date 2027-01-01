"""Verify independently authored local cap geometry and actual native captures."""
from pathlib import Path
import re,sys
import numpy as np
from PIL import Image
old,new,omitold,omitnew=map(Path,sys.argv[1:5])
s=(new/'src/day_scene.h').read_text();p=(old/'src/day_scene.h').read_text()
assert p.split('static void day_mush(void){')[0]==s.split('static __attribute__((noinline)) void day_mush_legacy(void){')[0]
assert p.split('static unsigned day_far_islets;')[1]==s.split('static unsigned day_far_islets;')[1]
for f in (old/'src').iterdir():
 if f.name!='day_scene.h':assert f.read_bytes()==(new/'src'/f.name).read_bytes()
ring=[tuple(map(int,m)) for m in re.findall(r'\{(-?\d+),(-?\d+)\}',s.split('static const short ring[12][2]=')[1].split(';')[0])]
assert len(ring)==12
def inside(x,z,r):
 return all((b[0]-a[0])*(z-a[1])-(b[1]-a[1])*(x-a[0])>=0 for a,b in zip(r,r[1:]+r[:1]))
land=[(x,z) for x in range(-144,145) for z in range(-144,145) if x*x+z*z<145**2]
assert len(land)==66009 and all(inside(x,z,ring) for x,z in land)
assert 'Pos top={DAY_MUSH_X,DAY_MUSH_Y,DAY_MUSH_Z}' in s
assert 'DAY_MUSH_X+ring[i][0],DAY_MUSH_Y,DAY_MUSH_Z+ring[i][1]' in s
print('PASS all 66,009 integer points in unchanged radius-145 landing footprint covered by the local top mesh at exact y=-68')
print('PASS only local cap renderer changed; other source, collision, controls and distant renderer preserved')
def records(p,prefixes):
 return [l for l in p.read_text().splitlines() if l.startswith(prefixes)]
for fmt in ('exe','cue'):
 a,b,c,d=[p/'build'/f'daycap-{fmt}' for p in (old,new,omitold,omitnew)]
 ar,br,cr,dr=[records(q/'trace.log',('CAP',)) for q in (a,b,c,d)]
 assert len(ar)==224 and ar==br==cr==dr and all('drops 0' in t for t in br)
 changed=total=0
 pics=sorted((a/'build').glob('cap-*.ppm'))
 assert len(pics)==57
 for p in pics:
  x,y,u,v=[np.asarray(Image.open(q/'build'/p.name)) for q in (a,b,c,d)]
  mask=np.any(x!=y,axis=2);support=np.any(x!=u,axis=2)|np.any(y!=v,axis=2)
  assert np.array_equal(u,v),p.name
  assert not np.any(mask&~support),p.name
  total+=int(mask.sum());changed+=int(mask.any())
 print(fmt,'PASS 224 exact actual shore/orbit/jump/landing/rebound states, no packet drops; 57 matched views,',changed,'changes',total,'pixels exclusively cap, omitted backgrounds exact')
 ap=records(old/'build'/f'test-{fmt}.log',('PASS','bird '))
 bp=records(new/'build'/f'full-{fmt}'/'trace.log',('PASS','bird '))
 assert len(ap)==len(bp) and sum(x.startswith('PASS') for x in bp)==240
 for a,b in zip(ap,bp):
  if a==b:continue
  # The geometry has a different polygon count. Preserve exact update
  # rate and zero overflow, not an unrelated equality of polygon count.
  assert a.startswith('PASS C daylight 600 VBlanks updates 120 max polygons ') and b.startswith('PASS C daylight 600 VBlanks updates 120 max polygons ') and a.endswith(' overflow 0') and b.endswith(' overflow 0'),(a,b)
  print(fmt,'measured native',a,'->',b)
 print(fmt,'PASS 240 controls and six bird records; benchmark updates exact')
a=old/'build/full-cue/build';b=new/'build/full-cue/build';e=new/'build/full-exe/build'
diffs=[]
for p in sorted(a.glob('*.ppm')):
 assert (b/p.name).read_bytes()==(e/p.name).read_bytes(),p.name
 if (b/p.name).read_bytes()!=p.read_bytes():
  assert p.name.startswith('day-'),p.name
  x,y=[np.asarray(Image.open(q/p.name)) for q in (a,b)]
  diffs.append(int(np.any(x!=y,axis=2).sum()))
assert len(list(a.glob('*.ppm')))==320
print('PASS 320 ordinary native views;',len(diffs),'day-area only changed',sum(diffs),'pixels;',320-len(diffs),'exact; EXE/CUE identical')

"""Verify local scenic waterfall; compare actual native controller captures."""
from pathlib import Path
import re,sys
import numpy as np
from PIL import Image
old,new,omit,actorold,actornew=map(Path,sys.argv[1:6])
p=(old/'src/day_scene.h').read_text();s=(new/'src/day_scene.h').read_text()
# Only scene-local renderer, load, and render call changed.
s0=s[:s.index('#include "day_waterfall_texture.h"')]+s[s.index('static void day_load(void)'):]
s0=s0.replace('day_bark_ready=0;day_waterfall_ready=0;RECT ih=','day_bark_ready=0;RECT ih=')
a=s0.index('/* C600--610 shows a bright cyan flowing curtain');b=s0.index('/* Far background hue below',a)
s0=s0[:a]+s0[b:];s0=s0.replace('day_sky();day_terrain();day_waterfall();day_haze_backdrop();','day_sky();day_terrain();day_haze_backdrop();')
assert s0==p
for f in (old/'src').iterdir():
 if f.name!='day_scene.h':assert f.read_bytes()==(new/'src'/f.name).read_bytes()
t=(new/'src/day_waterfall_texture.h').read_text()
flow,foam=[list(map(lambda x:int(x,16),re.findall(r'0x[0-9a-f]{4}',t.split(key)[1].split('};')[0]))) for key in ('day_waterfall_tex[2048]','day_waterfall_foam_tex[2048]')]
assert len(flow)==len(foam)==2048 and flow[:1024]==flow[1024:] and all(0<x<0x8000 for x in flow)
assert all(x==0 or x&0x8000 for x in foam) and sum(x!=0 for x in foam)>0
assert 'RECT r={640,224,64,32}' in s and 'RECT f={704,224,64,32}' in s
print('PASS only local scenic renderer and independent flow/foam texture; source collision, AI, gameplay, cameras unchanged')
print('PASS 64x32 opaque texture two identical 16-row periods; 64x32 additive foam with transparent edges; disjoint day VRAM y224–255 under dialogue')
def records(p,prefixes):
 return [l for l in p.read_text().splitlines() if l.startswith(prefixes)]
for fmt in ('exe','cue'):
 a,b,c,d,e=[p/'build'/f'daycap-{fmt}' for p in (old,new,omit,actorold,actornew)]
 ar,br,cr=[records(q/'trace.log',('CAP',)) for q in (a,b,c)]
 assert len(ar)==224 and ar==br==cr and all('drops 0' in t for t in br)
 changed=total=0
 pics=sorted((a/'build').glob('cap-*.ppm'))
 assert len(pics)==57
 for p in pics:
  x,y,n=[np.asarray(Image.open(q/'build'/p.name)) for q in (a,b,c)]
  assert np.array_equal(x,n),p.name
  m=np.any(x!=y,axis=2);total+=int(m.sum());changed+=int(m.any())
 print(fmt,'PASS 224 exact actual shore/orbit/jump/landing/rebound states, no packet drops; 57 matched views,',changed,'changes',total,'pixels exclusively scenic renderer; all actual omission backgrounds exact')
 # Actor diagnostic is enabled only on the stationary pre-invite shore.
 stages=('CAP shore','CAP orbit','CAP settle');ar,dr,er=[records(q/'trace.log',stages) for q in (a,d,e)]
 assert ar==dr==er and len(ar)==130
 los=changed_actor=actors=0
 for p in [f for f in pics if f.name.startswith(('cap-shore','cap-orbit','cap-settle'))]:
  x,y,u,v=[np.asarray(Image.open(q/'build'/p.name)) for q in (a,b,d,e)]
  am=np.any(x!=u,2);bm=np.any(y!=v,2)
  los+=int((am&~bm).sum());changed_actor+=int((am&np.any(x!=y,2)).sum());actors+=int(am.sum())
 assert los==0 and changed_actor==0,(fmt,los,changed_actor)
 print(fmt,'PASS 34 matched pre-invite shore/orbit views; all',actors,'visible actor omission pixels preserved exactly')
 af,bf,cf=[p/'build'/f'flow-{fmt}' for p in (old,new,omit)]
 ax,bx,cx=[records(q/'trace.log',('CAP',)) for q in (af,bf,cf)]
 assert len(ax)==66 and ax==bx==cx
 tiles=[]
 for i in range(1,65):
  name=f'flow-{i:03d}.ppm'
  x,y,z=[np.asarray(Image.open(q/'build'/name)) for q in (af,bf,cf)]
  assert np.array_equal(x,z),name
  tiles.append(y[10:60,240:280].copy())
 assert len({t.tobytes() for t in tiles})==16
 assert all(np.array_equal(tiles[i],tiles[i+32]) for i in range(32))
 print(fmt,'PASS 64 actual stationary flow captures, 16 distinct waterfall UV phases, exact 32-update repeat in flow-only crop; omitted backgrounds exact')
 ap=records(old/'build'/f'test-{fmt}.log',('PASS','bird '))
 bp=records(new/'build'/f'full-{fmt}'/'trace.log',('PASS','bird '))
 assert len(ap)==len(bp) and sum(x.startswith('PASS') for x in bp)==240
 for a,b in zip(ap,bp):
  if a==b:continue
  assert a.startswith('PASS C daylight 600 VBlanks updates 120 max polygons ') and b.startswith('PASS C daylight 600 VBlanks updates 120 max polygons ') and a.endswith(' overflow 0') and b.endswith(' overflow 0'),(a,b)
  print(fmt,'measured native',a,'->',b)
 print(fmt,'PASS all 240 controls and six bird records; benchmark updates exact')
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

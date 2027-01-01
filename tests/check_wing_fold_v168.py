"""Actual native 6/1/1 folded appendage regression, not source-pixel imitation."""

if not __debug__:
    raise SystemExit("Verification requires Python assertions; remove -O and PYTHONOPTIMIZE.")

import argparse, hashlib
from collections import Counter
from pathlib import Path
import numpy as np
from PIL import Image

p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path)
p.add_argument('baseline_probes',type=Path)
p.add_argument('current',type=Path)
p.add_argument('neutral',type=Path)
p.add_argument('--uncached',type=Path,help='Optional independently built uncached folded-shell trial')
a=p.parse_args()
def files(d):
 return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
b,n=files(a.baseline/'src'),files(a.current/'src')
assert set(b)==set(n) and {k for k in b if b[k]!=n[k]}=={'wing_scene.h'}
s=(a.baseline/'src/wing_scene.h').read_text();t=(a.current/'src/wing_scene.h').read_text()
i=s.index('static void wing_appendage_draw');j=s.index('/* Narrower lower',i)
x=t.index('/* Project the closed folded shell');y=t.index('/* Narrower lower',x)
assert s[:i]==t[:x] and s[j:]==t[y:]
assert s[s.index('static void wing_appendage_draw'):s.index(' Pos back[4][2];',i)]==t[t.index('static void wing_appendage_draw'):t.index(' // The PS1 tutorial views',x)]
assert s[s.index(' // Small pale binding',i):j]==t[t.index(' // Small pale binding',x):y]
assert (a.baseline/'tests/psx_harness.c').read_bytes()==(a.current/'tests/psx_harness.c').read_bytes()
assert (a.baseline/'tests/wing_late_harness.c').read_bytes()==(a.current/'tests/wing_late_harness.c').read_bytes()
neutral=s[:i]+'static void wing_appendage_draw(int side,int bob){\n'+s[s.index(' // Small pale binding',i):]
assert neutral==(a.neutral/'src/wing_scene.h').read_text()
print('PASS only the closed appendage shell mesh and local renderer change; preserved animated root, airborne blend, binding, textures, head, body, tether, collision, controls and tests')
# Verify the enumerated native topology, including same winding at both mirrored shells.
for side in [-1,1]:
 tris=[]
 def q(a,b,c,d,reverse):
  tris.extend(((a,c,b),(b,c,d)) if reverse else ((a,b,c),(b,d,c)))
 for j in range(3):
  for k in range(2):
   for s in [0,1]:
    q((s,j,k),(s,j+1,k),(s,j,k+1),(s,j+1,k+1),side>0 if s==0 else side<0)
  q((0,j,0),(0,j+1,0),(1,j,0),(1,j+1,0),side<0)
  q((0,j,2),(0,j+1,2),(1,j,2),(1,j+1,2),side>0)
 for j in [0,3]:
  for k in range(2):
   q((0,j,k),(0,j,k+1),(1,j,k),(1,j,k+1),(j==0)==(side>0))
 e=Counter((u,v) for tr in tris for u,v in zip(tr,tr[1:]+tr[:1]))
 assert (len(tris),len(e)//2,len({v for tr in tris for v in tr}))==(44,66,24)
 assert all(e.get((v,u),0)==1==c for (u,v),c in e.items())
assert all(k in t for k in ['wing_fold_panel(&xf[j][k],&xf[j+1][k],&xf[j][k+1],&xf[j+1][k+1],u,vv[k],v,vv[k+1],side>0)','wing_fold_panel(&xb[j][k],&xb[j+1][k],&xb[j][k+1],&xb[j+1][k+1],u,vv[k],v,vv[k+1],side<0)','wing_fold_edge(&xf[j][0],&xf[j+1][0],&xb[j][0],&xb[j+1][0],edge0,side<0)','wing_fold_edge(&xf[j][2],&xf[j+1][2],&xb[j][2],&xb[j+1][2],edge1,side>0)','wing_fold_edge(&xf[j][k],&xf[j][k+1],&xb[j][k],&xb[j][k+1],edge0,(j==0)==(side>0))'])
assert 'a->z<104||b->z<104||c->z<104' in t
print('PASS each mirrored shell 24 vertices, 44 triangles, 66 undirected edges; every oriented edge paired in reverse; near-plane fallback retained')
def lines(d,tag):return [x for x in (d/'trace.log').read_text().splitlines() if x.startswith(tag)]
def img(p):return np.asarray(Image.open(p).convert('RGB'))
for fmt in ('exe','cue'):
 for mode,num,changes,pixels in [('wingmodel',67,67,455731),('winglate',68,66,351384)]:
  b,c,o=[d/f'{mode}-{fmt}' for d in (a.baseline_probes,a.current/'build',a.neutral/'build')]
  tag='WINGMODEL ' if mode=='wingmodel' else 'WINGLATE '
  traces=[lines(d,tag) for d in (b,c,o)]
  assert all(len(tr)==num for tr in traces)
  assert all([x.split(' packetbytes ')[0] for x in tr]==[x.split(' packetbytes ')[0] for x in traces[0]] for tr in traces)
  assert all(x.endswith('drop 0') for x in traces[1])
  names=[{f.name for f in d.glob(f'{mode}-*.ppm')} for d in (b,c,o)]
  assert names[0]==names[1]==names[2] and len(names[0])==num
  changed=0;total=0
  for f in sorted(names[0]):
   u,v,w=[img(d/f) for d in (b,c,o)]
   delta=np.any(u!=v,2);support=np.any(u!=w,2)|np.any(v!=w,2)
   assert not (delta&~support).any(),f
   changed+=int(delta.any());total+=int(delta.sum())
   if a.uncached:assert (a.uncached/f'{mode}-{fmt}'/f).read_bytes()==(c/f).read_bytes(),f
  assert (changed,total)==(changes,pixels)
  if a.uncached:
   assert lines(a.uncached/f'{mode}-{fmt}',tag)==traces[1]
  assert lines(b,'WINGBENCH ')==['WINGBENCH idle 600 VBlanks updates 200 peak 41112 overflow 0']
  assert lines(c,'WINGBENCH ')==['WINGBENCH idle 600 VBlanks updates 200 peak 40932 overflow 0']
  assert lines(b,'WINGSTRESS ')==['WINGSTRESS 186 sampled advance updates, peak 45392 overflow 0']
  assert lines(c,'WINGSTRESS ')==['WINGSTRESS 186 sampled advance updates, peak 45180 overflow 0']
  if mode=='winglate':
   assert lines(b,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 1110 peak 42920 overflow 0']
   assert lines(c,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 1094 peak 42760 overflow 0']
  print(f'PASS {fmt} {mode}: {num} matched poses, {changed} changed, {total} pixels solely paired appendage omission support; normalized actual guest states exact; no drops')
 if a.uncached:print(f'PASS {fmt}: all 135 projected-cache frames and packet records byte-identical to uncached closed shell')
 print(f'PASS {fmt}: idle 200/600 VBlanks unchanged, advance 186 updates, late 329 updates 1110→1094 VBlanks; peaks 41112→40932,45392→45180,42920→42760')
for fmt in ('exe','cue'):
 o=(a.baseline/'build'/f'test-{fmt}.log').read_text().splitlines()
 n=(a.current/'build'/f'test-{fmt}.log').read_text().splitlines()
 op=[x for x in o if x.startswith('PASS')];npas=[x for x in n if x.startswith('PASS')]
 assert len(op)==len(npas)==240
 assert op==npas,[(x,y) for x,y in zip(op,npas) if x!=y]
 assert [x for x in o if x.startswith('bird ')]==[x for x in n if x.startswith('bird ')]
 print(f'PASS {fmt}: 240 native controller checks and all bird timings/positions exact')
base=a.baseline/'build';now=a.current/'build'
names={x.name for x in base.glob('*.ppm')}
assert names=={x.name for x in now.glob('*.ppm')} and len(names)==320
changed=[f for f in sorted(names) if (base/f).read_bytes()!=(now/f).read_bytes()]
assert all(f.startswith('wing-') for f in changed),changed
for name in names:assert (now/'full-exe/build'/name).read_bytes()==(now/'full-cue/build'/name).read_bytes()
pixels=sum(int(np.any(img(base/f)!=img(now/f),2).sum()) for f in changed)
print(f'PASS full suite: 320 frames, {len(changed)} wing-only changed ({pixels} pixels), {320-len(changed)} byte-identical; EXE/CUE exact')

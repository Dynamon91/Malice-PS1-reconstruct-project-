"""Actual local crest study, source-palette direction and cached native poses."""
if not __debug__:
 raise SystemExit("Verification requires Python assertions; remove -O and PYTHONOPTIMIZE.")
from pathlib import Path
from collections import Counter
import argparse,hashlib
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','baseline_crest','current','neutral','uncached'):p.add_argument(v,type=Path)
a=p.parse_args()
def sources(d):return {x.name:hashlib.sha256(x.read_bytes()).digest() for x in (d/'src').iterdir() if x.is_file()}
b,n=sources(a.baseline),sources(a.current)
assert b.keys()==n.keys() and {x for x in b if b[x]!=n[x]}=={'wing_scene.h'}
s=(a.baseline/'src/wing_scene.h').read_text();t=(a.current/'src/wing_scene.h').read_text()
i=s.index(' // Elevated segmented warm crest, visible above the rear rider in C174.')
j=s.index(' // Small pale angular surface highlights',i)
x=t.index(' // C174--198.5 shows a repeating warm stacked form:');y=t.index(' // Small pale angular surface highlights',x)
h=t.index('// Cache the local world-space crest projections')
k=t.index('static void wing_leading_form',h)
assert s[:i]==t[:h]+t[k:x] and s[j:]==t[y:]
assert s[:i]+s[j:]==(a.neutral/'src/wing_scene.h').read_text()
for h in ('psx_harness.c','wing_late_harness.c'):
 assert (a.baseline/'tests'/h).read_bytes()==(a.current/'tests'/h).read_bytes()
assert 'int phase=(isin(wing_flap*468)+4096)/32;' in t
assert 'if(j<2)h=yy[j];' in t
assert 'wing_crest_tri(&bottom,&r[0][i],&r[0][n]' in t
assert 'wing_crest_tri(&r[j][n],&r[j][i],&r[j+1][i],col)' in t
print('PASS only the local closed leading crest and its projection cache change; tether, leading body, rider geometry/material, controls and collision source exact')
# The nine nonzero rings and two end centres form a closed mirrored tube.
tris=[];N=6
for i in range(N):
 n=(i+1)%N
 tris.append(('bottom',(0,i),(0,n)))
 for j in range(8):
  tris.extend((((j,n),(j,i),(j+1,n)),((j,i),(j+1,i),(j+1,n))))
 tris.append(((8,n),(8,i),'top'))
e=Counter((u,v) for tr in tris for u,v in zip(tr,tr[1:]+tr[:1]))
assert (len(tris),len(e)//2,len({v for tr in tris for v in tr}))==(108,162,56)
assert all(e.get((v,u),0)==1==c for (u,v),c in e.items())
print('PASS closed crest: 56 distinct mesh vertices,108 triangles,162 edges; directed edges paired')
def img(p):return np.array(Image.open(p).convert('RGB')).astype(np.int32)
def lines(d,tag):return [x for x in (d/'trace.log').read_text().splitlines() if x.startswith(tag)]
for fmt in ('exe','cue'):
 for mode,num,changes,pixels in [('wingcrest',80,80,36886),('wingmodel',67,66,23123),('winglate',68,66,16765)]:
  b=(a.baseline_crest if mode=='wingcrest' else a.baseline/'build')/f'{mode}-{fmt}'
  c,o,u=[d/'build'/f'{mode}-{fmt}' for d in (a.current,a.neutral,a.uncached)]
  tag=mode.upper()+' ';ts=[lines(d,tag) for d in (b,c,o,u)]
  assert all(len(tr)==num for tr in ts)
  assert all([x.split(' packetbytes ')[0] for x in tr]==[x.split(' packetbytes ')[0] for x in ts[0]] for tr in ts)
  assert ts[1]==ts[3] and all(x.endswith('drop 0')for x in ts[1])
  names=[{f.name for f in d.glob(f'{mode}-*.ppm')}for d in (b,c,o,u)]
  assert all(names[0]==x for x in names) and len(names[0])==num
  changed=total=0
  for f in sorted(names[0]):
   x,y,z,k=[img(d/f)for d in (b,c,o,u)]
   assert np.array_equal(y,k),f
   delta=np.any(x!=y,2);support=np.any(x!=z,2)|np.any(y!=z,2)
   assert not (delta&~support).any(),f
   changed+=int(delta.any());total+=int(delta.sum())
  assert (changed,total)==(changes,pixels)
  print(f'PASS {fmt} {mode}: {num} matched actual frames, {changed} crest-local changes ({total} pixels), normalized state records exact, cache and uncached images/packet records byte-identical')
  assert lines(b,'WINGBENCH ')==['WINGBENCH idle 600 VBlanks updates 200 peak 40932 overflow 0']
  assert lines(c,'WINGBENCH ')==['WINGBENCH idle 600 VBlanks updates 200 peak 40512 overflow 0']
  if mode!='wingcrest':
   assert lines(b,'WINGSTRESS ')==['WINGSTRESS 186 sampled advance updates, peak 45180 overflow 0']
   assert lines(c,'WINGSTRESS ')==['WINGSTRESS 186 sampled advance updates, peak 44740 overflow 0']
  if mode=='winglate':
   assert lines(b,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 1094 peak 42760 overflow 0']
   assert lines(c,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 1067 peak 42320 overflow 0']
   assert lines(u,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 1115 peak 42320 overflow 0']
 print(f'PASS {fmt}: idle rate exact, late moving 329 updates 1094→1067 VBlanks (uncached trial1115); zero drops and lower packet peaks')
# Local source warm-colour sample masks: C180–185 at 24fps, C199–201
# held out at 4fps. Native and original camera/geometry are not matched.
Q=[np.array([[56,21,0],[80,42,0],[115,72,1],[156,107,7],[179,128,16]]),np.array([[58,22,0],[80,46,0],[118,75,1],[158,107,8],[179,125,15]])]
o=a.neutral/'build/wingcrest-cue'
results=[]
for root in (a.baseline_crest/'wingcrest-cue',a.current/'build/wingcrest-cue'):
 vals=[];sizes=[];signal=[]
 for f in sorted(root.glob('wingcrest-*.ppm')):
  x,y=[img(d/f.name)for d in(root,o)]
  m=np.any(x!=y,2)&(x[:,:,0]>40)&(x[:,:,0]>x[:,:,1]*1.18)&(x[:,:,0]>x[:,:,2]*2)
  yy,xx=np.where(m);sizes.append((xx.max()-xx.min()+1,yy.max()-yy.min()+1,len(xx)))
  vals.append(x[m]);signal.append(x[m,0].mean())
 q=np.percentile(np.concatenate(vals),[10,25,50,75,90],axis=0).astype(int)
 results.append([int(np.abs(q-v).sum())for v in Q])
 print('Native warm-pixel bbox 10/50/90 quantiles:',np.percentile(sizes,[10,50,90],axis=0).astype(int).tolist())
 if root==a.current/'build/wingcrest-cue':
  x=np.array(signal);x=(x-x.mean())/x.std()
  r=[float(np.dot(x[:-i],x[i:])/(len(x)-i))for i in range(1,21)]
  assert r[8]>.98 and r[17]>.93
  print(f'PASS native warm-colour cycle repeat lag9/18 updates (0.45/0.90s idle), correlations {r[8]:.3f}/{r[17]:.3f}; source dense sample repeats around 10–11/21 frames at24fps')
assert results==[[518,528],[133,119]],results
print('PASS selected local source RGB distance 518→133; held-out 528→119 (not a global fidelity score)')
for fmt in ('exe','cue'):
 o=(a.baseline/'build'/f'test-{fmt}.log').read_text().splitlines()
 n=(a.current/'build'/f'test-{fmt}.log').read_text().splitlines()
 op=[x for x in o if x.startswith('PASS')];npas=[x for x in n if x.startswith('PASS')]
 assert len(op)==len(npas)==240 and op==npas
 assert [x for x in o if x.startswith('bird ')]==[x for x in n if x.startswith('bird ')]
 print(f'PASS {fmt}: all 240 controls and six bird records exact')
base=a.baseline/'build';now=a.current/'build';names={x.name for x in base.glob('*.ppm')}
assert names=={x.name for x in now.glob('*.ppm')} and len(names)==320
changed=[f for f in sorted(names) if (base/f).read_bytes()!=(now/f).read_bytes()]
assert all(f.startswith('wing-') for f in changed),changed
for name in names:assert (now/'full-exe/build'/name).read_bytes()==(now/'full-cue/build'/name).read_bytes()
pixels=sum(int(np.any(img(base/f)!=img(now/f),2).sum()) for f in changed)
print(f'PASS full suite: 320 frames, {len(changed)} wing-only changed ({pixels} pixels), {320-len(changed)} byte-identical; EXE/CUE exact')

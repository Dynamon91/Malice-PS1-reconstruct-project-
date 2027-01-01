"""Actual native lower-body study, preserved sole plane and verified source-local cues."""
if not __debug__:
 raise SystemExit("Verification requires Python assertions; remove -O and PYTHONOPTIMIZE.")
from pathlib import Path
from collections import Counter
import argparse,hashlib,re
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','current','neutral','stance'):p.add_argument(v,type=Path)
a=p.parse_args()
def sources(d):return {x.name:hashlib.sha256(x.read_bytes()).digest() for x in (d/'src').iterdir() if x.is_file()}
b,n=sources(a.baseline),sources(a.current)
assert b.keys()==n.keys() and {x for x in b if b[x]!=n[x]}=={'wing_scene.h'}
s=(a.baseline/'src/wing_scene.h').read_text();t=(a.current/'src/wing_scene.h').read_text()
h=t.index('// C204, C238 and C248 show long dark red-brown boot shafts,');k=t.index('static void wing_rider_draw',h)
o=t[:h]+t[k:]
x=o.index('// C204 dark forest boots versus C248 gold-lit ground.');y=o.index('wing_rider_head(bob,red);',x)
o=o[:x]+o[y:]
o=o.replace('a_ell(0,-61,0,17,11,15,0x152744);','a_ell(0,-53,0,20,19,17,0x163a86);').replace('a_limb((Pos){side*11,-57,0},(Pos){side*30,-15,k},8,6,0x142444);','a_limb((Pos){side*11,-55,0},(Pos){side*20,-15,k},10,7,0x173582);').replace('wing_boot_draw(side,k,boot);','a_ell(side*20,-11,k+5,20,11,26,boot);')
assert o==s
neutral=s.replace('a_ell(0,-53,0,20,19,17,0x163a86);','').replace('  a_limb((Pos){side*11,-55,0},(Pos){side*20,-15,k},10,7,0x173582);\n','').replace('  a_ell(side*20,-11,k+5,20,11,26,boot);\n','')
assert neutral==(a.neutral/'src/wing_scene.h').read_text()
st=(a.stance/'src/wing_scene.h').read_text();x=t.index('// C204 dark forest boots versus C248 gold-lit ground.');y=t.index('wing_rider_head(bob,red);',x)
assert t[:x]+t[y:]==st
assert 'if(!red&&!(day_hurt_timer&&(day_hurt_timer&4)))' in t
assert 'if(day_hurt_timer&&(day_hurt_timer&4))c=((128+((c>>16)&255)/2)<<16)|((((c>>8)&255)/5)<<8)|((c&255)/5);' in t
for h in ('psx_harness.c','wing_late_harness.c'):
 assert (a.baseline/'tests'/h).read_bytes()==(a.current/'tests'/h).read_bytes()
print('PASS only the local pelvis, legs, closed boots, and source-guided boot lighting change; head, wings, torso, tether, leading form, collision and controls exact')
assert 'static const short yy[]={0,-5,-13,-31};' in t
assert 'side*30,0,k+7' in t and 'side*30,-31,k-1' in t
assert 'side*(30+splay)+mul(rx[j],cs[i])' in t and 'j<2?mul(11,sn[i]>0?sn[i]:0)' in t
# A conservative local bound: max x<=30+11+22=63; upright/crouched sole y=0,
# down pose y=-25+x/5 is still <=-13 before scaling. Visual feet do not
# penetrate the local ground plane under these model transforms.
assert -25+63//5<0
tris=[];N=6
for i in range(N):
 n=(i+1)%N
 tris.append(('bottom',(0,i),(0,n)))
 for j in range(3):tris.extend((((j,n),(j,i),(j+1,n)),((j,i),(j+1,i),(j+1,n))))
 tris.append(((3,n),(3,i),'top'))
e=Counter((u,v) for tr in tris for u,v in zip(tr,tr[1:]+tr[:1]))
assert (len(tris),len(e)//2,len({v for tr in tris for v in tr}))==(48,72,26)
assert all(e.get((v,u),0)==1==c for (u,v),c in e.items())
print('PASS each closed boot 26 vertices,48 triangles,72 undirected edges; same sole plane y0 and conservative down-pose bound; no full-body collision claim')
def img(p):return np.array(Image.open(p).convert('RGB')).astype(np.int32)
def lines(d,tag):return [x for x in (d/'trace.log').read_text().splitlines() if x.startswith(tag)]
for fmt in ('exe','cue'):
 for mode,num,changes,pixels in [('wingcrest',80,80,97520),('wingmodel',67,67,62990),('winglate',68,66,63092)]:
  b,c,o,st=[d/'build'/f'{mode}-{fmt}' for d in (a.baseline,a.current,a.neutral,a.stance)]
  tag=mode.upper()+' ';ts=[lines(d,tag) for d in (b,c,o,st)]
  assert all(len(tr)==num for tr in ts)
  assert all([x.split(' packetbytes ')[0] for x in tr]==[x.split(' packetbytes ')[0] for x in ts[0]] for tr in ts)
  assert ts[1]==ts[3] and all(x.endswith('drop 0')for x in ts[1])
  names=[{f.name for f in d.glob(f'{mode}-*.ppm')}for d in (b,c,o,st)]
  assert all(names[0]==z for z in names) and len(names[0])==num
  changed=total=air=0
  for f in sorted(names[0]):
   x,y,z,k=[img(d/f)for d in (b,c,o,st)]
   delta=np.any(x!=y,2);support=np.any(x!=z,2)|np.any(y!=z,2)
   assert not (delta&~support).any(),f
   changed+=int(delta.any());total+=int(delta.sum())
   if mode=='winglate':
    row=next(l for l in ts[0] if l.startswith('WINGLATE '+f[len('winglate-'):-4]+' '))
    _,py,pz=map(int,re.search(r' root (-?\d+) (-?\d+) (-?\d+)',row).groups())
    if py<0 and 3300<pz<6600:assert np.array_equal(y,k),f;air+=1
  assert (changed,total)==(changes,pixels)
  if mode=='winglate':assert air==7
  print(f'PASS {fmt} {mode}: {num} matched actual frames, {changed} lower-body changes ({total} pixels), normalized actual route records exact')
  assert lines(b,'WINGBENCH ')==['WINGBENCH idle 600 VBlanks updates 200 peak 40616 overflow 0']
  assert lines(c,'WINGBENCH ')==['WINGBENCH idle 600 VBlanks updates 200 peak 40636 overflow 0']
  if mode!='wingcrest':
   assert lines(b,'WINGSTRESS ')==['WINGSTRESS 186 sampled advance updates, peak 44844 overflow 0']
   assert lines(c,'WINGSTRESS ')==['WINGSTRESS 186 sampled advance updates, peak 44844 overflow 0']
  if mode=='winglate':
   assert lines(b,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 1069 peak 42424 overflow 0']
   assert lines(c,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 1040 peak 42488 overflow 0']
   print(f'PASS {fmt}: all seven sampled red-airborne frames byte-identical to geometry-only trial; lighting gate retains red cast/flash path')
 print(f'PASS {fmt}: idle rate 200/600 unchanged, late 329 updates 1069→1040 VBlanks, zero dropped packets')
# Selected local colour and size direction from manually isolated source boot polygons,
# C204 dark forest and C248 bright golden platform. Different camera/phase.
refs=[np.array([[23,0,0],[26,1,0],[34,5,0],[49,11,3],[89,30,6]]),
 np.array([[49,0,0],[63,3,0],[81,15,1],[108,40,10],[144,71,22]])]
for mode,name,ref,expected in [('wingmodel','run',refs[0],[542,148]),('winglate','advance-0240',refs[1],[348,249])]:
 f=f'{mode}-{name}.ppm';o=img(a.neutral/'build'/f'{mode}-cue'/f);scores=[];sizes=[]
 for root in (a.baseline,a.current):
  x=img(root/'build'/f'{mode}-cue'/f)
  m=np.any(x!=o,2)&(x[:,:,0]>20)&(x[:,:,0]>x[:,:,1]*1.3)&(x[:,:,0]>x[:,:,2]*1.5)
  yy,xx=np.where(m);sizes.append((xx.max()-xx.min()+1,yy.max()-yy.min()+1))
  q=np.percentile(x[m],[10,25,50,75,90],axis=0).astype(int);scores.append(int(np.abs(q-ref).sum()))
 assert scores==expected
 assert sizes==([(29,15),(40,19)] if mode=='wingmodel' else [(29,14),(40,18)])
 print(f'PASS {name} visible red boot span {sizes[0]}→{sizes[1]}, local source palette distance {scores[0]}→{scores[1]}')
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

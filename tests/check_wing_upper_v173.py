"""Actual native rider upper-body shape, local colour and fixed tether anchor."""
if not __debug__:
 raise SystemExit("Verification requires Python assertions; remove -O and PYTHONOPTIMIZE.")
from pathlib import Path
from collections import Counter
import argparse,hashlib
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','current','neutral'):p.add_argument(v,type=Path)
a=p.parse_args()
def sources(d):return {x.name:hashlib.sha256(x.read_bytes()).digest() for x in (d/'src').iterdir() if x.is_file()}
b,n=sources(a.baseline),sources(a.current)
assert b.keys()==n.keys() and {x for x in b if b[x]!=n[x]}=={'wing_scene.h'}
s=(a.baseline/'src/wing_scene.h').read_text();t=(a.current/'src/wing_scene.h').read_text()
h=t.index('// C204 and C248: fitted dark green sleeveless top, narrow pale');k=t.index('static void wing_rider_draw',h)
o=(t[:h]+t[k:]).replace('wing_vest_draw();','a_ell(0,-82,0,21,28,16,0x6f9566);').replace('  wing_upper_arm_draw(side,red);','  a_limb((Pos){side*17,-109,0},(Pos){side*41,-88,7},7,5,0xc3b577);\n  a_ell(side*44,-86,10,7,7,7,0xf6c84c);')
assert o==s
neutral=s.replace('a_ell(0,-82,0,21,28,16,0x6f9566);','').replace('  a_limb((Pos){side*17,-109,0},(Pos){side*41,-88,7},7,5,0xc3b577);\n','').replace('  a_ell(side*44,-86,10,7,7,7,0xf6c84c);\n','')
assert neutral==(a.neutral/'src/wing_scene.h').read_text()
for f in ('psx_harness.c','wing_late_harness.c'):
 assert (a.baseline/'tests'/f).read_bytes()==(a.current/'tests'/f).read_bytes()
assert 'hand=(Pos){-44,-86,10};' in t[h:k] and 'Pos a=alice_local(-44,-86,10),b={x-29,-148,z-32};' in t
assert 'elbow=(Pos){31,-83,swing};hand=(Pos){37,-61,5+swing};' in t[h:k]
assert 'static const short yy[]={-70,-75,-82,-94,-108};' in t[h:k]
assert 'unsigned c=j<2?skin:vest;' in t[h:k]
assert 'a_ell(0,-61,0,17,11,15,0x152744);' in t
assert 'wing_boot_tint(glove,l)' in t[h:k]
print('PASS only the local fitted vest, pale waist, two bent slim arm/glove lofts and vest shading change; hand anchor, head, legs, wings, tether, collision and controls exact')
for name,R,num in [('vest',5,(60,90,32)),('arm',4,(48,72,26))]:
 tris=[];N=6
 for i in range(N):
  n=(i+1)%N
  tris.append(('bottom',(0,i),(0,n)))
  for j in range(R-1):tris.extend((((j,n),(j,i),(j+1,n)),((j,i),(j+1,i),(j+1,n))))
  tris.append(((R-1,n),(R-1,i),'top'))
 e=Counter((u,v) for tr in tris for u,v in zip(tr,tr[1:]+tr[:1]))
 assert (len(tris),len(e)//2,len({v for tr in tris for v in tr}))==num
 assert all(e.get((v,u),0)==1==c for (u,v),c in e.items())
 print(f'PASS closed {name}: {num[2]} vertices, {num[0]} triangles, {num[1]} undirected edges; every directed edge paired')
def img(p):return np.array(Image.open(p).convert('RGB')).astype(np.int32)
def lines(d,tag):return [x for x in (d/'trace.log').read_text().splitlines() if x.startswith(tag)]
for fmt in ('exe','cue'):
 for mode,num,changes,pixels in [('wingcrest',80,80,72667),('wingmodel',67,67,42431),('winglate',68,66,32112)]:
  b,c,o=[d/'build'/f'{mode}-{fmt}' for d in (a.baseline,a.current,a.neutral)]
  tag=mode.upper()+' ';ts=[lines(d,tag) for d in (b,c,o)]
  assert all(len(tr)==num for tr in ts)
  assert all([x.split(' packetbytes ')[0] for x in tr]==[x.split(' packetbytes ')[0] for x in ts[0]] for tr in ts)
  assert all(x.endswith('drop 0')for x in ts[1])
  names=[{f.name for f in d.glob(f'{mode}-*.ppm')}for d in (b,c,o)]
  assert names[0]==names[1]==names[2] and len(names[0])==num
  changed=total=0
  for f in sorted(names[0]):
   x,y,z=[img(d/f)for d in (b,c,o)]
   delta=np.any(x!=y,2);support=np.any(x!=z,2)|np.any(y!=z,2)
   assert not (delta&~support).any(),f
   changed+=int(delta.any());total+=int(delta.sum())
  assert (changed,total)==(changes,pixels)
  print(f'PASS {fmt} {mode}: {num} matched actual frames, {changed} upper-body changes ({total} pixels), normalized actual route records exact')
  assert lines(b,'WINGBENCH ')==['WINGBENCH idle 600 VBlanks updates 200 peak 40636 overflow 0']
  assert lines(c,'WINGBENCH ')==['WINGBENCH idle 600 VBlanks updates 200 peak 39736 overflow 0']
  if mode!='wingcrest':
   assert lines(b,'WINGSTRESS ')==['WINGSTRESS 186 sampled advance updates, peak 44844 overflow 0']
   assert lines(c,'WINGSTRESS ')==['WINGSTRESS 186 sampled advance updates, peak 43764 overflow 0']
  if mode=='winglate':
   assert lines(b,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 1040 peak 42488 overflow 0']
   assert lines(c,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 967 peak 41388 overflow 0']
 print(f'PASS {fmt}: idle rate 200/600 unchanged, late 329 updates 1040→967 VBlanks, zero dropped packets and lower peak packet bytes')
# Selected green class source regions C204 dark forest and C248 golden
# ground; source and native viewpoints/phase differ.
refs=[np.array([[0,20,0],[0,25,0],[5,30,1],[29,58,13],[57,79,44]]),
 np.array([[1,34,0],[11,41,0],[35,70,0],[88,110,7],[100,121,17]])]
for mode,name,ref,expect in [('wingmodel','run',refs[0],[1032,255]),('winglate','advance-0240',refs[1],[774,390])]:
 f=f'{mode}-{name}.ppm';o=img(a.neutral/'build'/f'{mode}-cue'/f);scores=[];counts=[]
 for root in (a.baseline,a.current):
  x=img(root/'build'/f'{mode}-cue'/f)
  m=np.any(x!=o,2)&(x[:,:,1]>15)&(x[:,:,1]>x[:,:,0]*1.15)&(x[:,:,1]>x[:,:,2]*1.15)
  q=np.percentile(x[m],[10,25,50,75,90],axis=0).astype(int);scores.append(int(np.abs(q-ref).sum()));counts.append(int(m.sum()))
 assert scores==expect and counts==[175,62]
 print(f'PASS {name}: visible local green pixels175→62 (short fitted vest), selected source palette distance {scores[0]}→{scores[1]}')
for name,expected in [('tunnel',52),('advance-0240',9),('advance-0080',14)]:
 f=f'winglate-{name}.ppm';o=img(a.neutral/'build/winglate-cue'/f);counts=[]
 for root in (a.baseline,a.current):
  x=img(root/'build/winglate-cue'/f)
  m=np.any(x!=o,2)&(x[:,:,0]>40)&(x[:,:,0]>x[:,:,1]*1.8)&(x[:,:,0]>x[:,:,2]*1.8)
  counts.append(int(m.sum()))
 assert counts==[0,expected],(f,counts)
 print(f'PASS {name}: observed red glove pixels appear in actual upper-body support, 0→{expected}')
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

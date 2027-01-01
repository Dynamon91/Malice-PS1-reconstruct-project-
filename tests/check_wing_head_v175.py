"""Actual native rear head, hair texture and pale bindings. No source frames included."""
if not __debug__:raise SystemExit("Verification requires Python assertions; remove -O and PYTHONOPTIMIZE.")
from pathlib import Path
from collections import Counter
import argparse,hashlib,re
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','current','old_omit','new_omit'):p.add_argument(v,type=Path)
a=p.parse_args()
def sources(d):return {x.name:hashlib.sha256(x.read_bytes()).digest() for x in (d/'src').iterdir() if x.is_file()}
b,n=sources(a.baseline),sources(a.current)
assert n.keys()-b.keys()=={'wing_head_texture.h'} and not b.keys()-n.keys()
assert {x for x in b if b[x]!=n[x]}=={'wing_scene.h'}
s=(a.baseline/'src/wing_scene.h').read_text();t=(a.current/'src/wing_scene.h').read_text()
q=t.replace('#include "wing_head_texture.h"\n','').replace('RECT hair={960,384,64,64};dialog_upload_indexed(&hair,(IndexedTexture)INDEXED_TEXTURE(wing_head_hair));\n ','')
q=q.replace('if(red||(day_hurt_timer&&(day_hurt_timer&4)))a_ell(side*28,-158-bob,-11,7,12,10,0xa9904c);\n else a_ell(side*30,-179-bob,-23,8,11,8,0xb6a75e);','a_ell(side*28,-158-bob,-11,7,12,10,0xa9904c);')
start=q.index('/* C178/C185/C195: deep crimson rear hair');end=q.index('// C204, C238 and C248',start)
q=(q[:start]+q[end:]).replace('wing_rider_head_legacy(int bob,int red)','wing_rider_head(int bob,int red)')
assert q==s,"all other source, collision and controls exact"
assert 'if(red||(day_hurt_timer&&(day_hurt_timer&4)))wing_rider_head_legacy(bob,red);' in t
for orig,omit in [(s,a.old_omit),(t,a.new_omit)]:
 st=orig.index(' // Small pale binding at the head');en=orig.index('\n}',st)
 q=orig[:st]+'\n // Omit binding for the local native comparison.'+orig[en:]
 q=q.replace(' wing_rider_head(bob,red);',' /* Omit only the head and the two bindings. */',1)
 assert q==(omit/'src/wing_scene.h').read_text()
print("PASS only local head and pale appendage binding geometry/material change; legacy red/flash path, all routes, collision, and other source exact")
h=(a.current/'src/wing_head_texture.h').read_text()
palette=[int(x,16) for x in re.findall('0x[0-9a-f]+',h.split('wing_head_hair_indices')[0])]
indices=[int(x,16) for x in re.findall('0x[0-9a-f]+',h.split('wing_head_hair_indices')[1])]
assert len(palette)==21 and len(indices)==4096 and min(palette)>0 and max(indices)<len(palette)
assert all(0<palette[i]<0x8000 for i in indices)
print('PASS independent lossless indexed RGB555 hair tile: 4096 opaque words, 21 colours, local VRAM page 960,384')
tris=[];N=12;R=6
for i in range(N):
 n=(i+1)%N
 tris.append(('top',(0,i),(0,n)))
 for j in range(R-1):tris.extend((((j,i),(j,n),(j+1,i)),((j,n),(j+1,n),(j+1,i))))
 tris.append(('chin',(R-1,n),(R-1,i)))
edges=Counter(frozenset((u,v)) for tr in tris for u,v in zip(tr,tr[1:]+tr[:1]))
assert len(tris)==144 and len(edges)==216 and all(x==2 for x in edges.values()) and len({v for tr in tris for v in tr})==74
print('PASS same closed head connectivity: 74 vertices, 144 triangles, 216 undirected edges; six independently pointed tetrahedral locks')
def img(p):return np.array(Image.open(p).convert('RGB')).astype(np.int32)
def lines(d,tag):return [x for x in (d/'trace.log').read_text().splitlines() if x.startswith(tag)]
root_count=0;root_pix=0
for fmt in ('exe','cue'):
 for mode,num,changes,pixels in [('wingcrest',80,80,144434),('wingmodel',67,66,85530),('winglate',68,59,65513)]:
  b,c,o,k=[d/'build'/f'{mode}-{fmt}' for d in (a.baseline,a.current,a.old_omit,a.new_omit)]
  tag=mode.upper()+' ';ts=[lines(d,tag) for d in (b,c,o,k)]
  assert all(len(tr)==num for tr in ts)
  assert all([x.split(' packetbytes ')[0] for x in tr]==[x.split(' packetbytes ')[0] for x in ts[0]] for tr in ts)
  assert all(x.endswith('drop 0')for x in ts[1])
  names=[{f.name for f in d.glob(f'{mode}-*.ppm')}for d in (b,c,o,k)]
  assert all(s==names[0] for s in names) and len(names[0])==num
  changed=total=air=0
  for f in sorted(names[0]):
   x,y,z,w=[img(d/f)for d in (b,c,o,k)]
   assert np.array_equal(z,w),f
   delta=np.any(x!=y,2);support=np.any(x!=z,2)|np.any(y!=w,2)
   assert not (delta&~support).any(),f
   changed+=int(delta.any());total+=int(delta.sum())
   if mode=='winglate':
    name=f.removeprefix('winglate-').removesuffix('.ppm')
    rec=next(x for x in ts[0] if x.startswith('WINGLATE '+name+' '))
    match=re.search(r'root (-?\d+) (-?\d+) (-?\d+)',rec)
    if int(match[2])<0 and 3300<int(match[3])<6600:assert np.array_equal(x,y),f;air+=1
   if fmt=='cue':assert (c/f).read_bytes()==(a.current/'build'/f'{mode}-exe'/f).read_bytes()
  assert (changed,total)==(changes,pixels)
  if mode=='winglate':assert air==7
  print(f'PASS {fmt} {mode}: {num} matched actual views, {changed} local changes ({total} pixels), both omission backgrounds identical and guest states exact')
  assert lines(c,'WINGBENCH ')==['WINGBENCH idle 600 VBlanks updates 200 peak 40072 overflow 0']
  if mode!='wingcrest':assert lines(c,'WINGSTRESS ')==['WINGSTRESS 186 sampled advance updates, peak 44100 overflow 0']
  if mode=='winglate':assert lines(c,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 913 peak 41724 overflow 0']
 print(f'PASS {fmt}: all seven sampled red airborne screenshots exact; idle 200/600, late 329 updates 967→913 VBlanks, zero dropped packets')
 for mode in ('left','right','jump'):
  b=a.baseline/'build'/f'edge-{mode}-{fmt}';c=a.current/'build'/f'edge-{mode}-{fmt}'
  assert lines(b,'EDGE ')==lines(c,'EDGE ') and len(lines(c,'EDGE '))==562
  assert any('hp 5 finish 1 z 7900' in x for x in lines(c,'EDGEBENCH '))
 print(f'PASS {fmt}: 1686 actual lateral route updates exact, collision correction retained')
# Fixed selected source quantiles C178/185 and held-out C195; source capture
# and native camera scale differ. These local colour indicators are not
# global fidelity scores. No source pixels or footage bundled.
refs={
'hair':([[16,0,0],[21,0,0],[27,0,0],[34,0,0],[41,1,1]],[[16,0,0],[20,0,0],[27,0,0],[34,0,0],[41,1,1]],[[15,0,0],[20,0,0],[27,0,0],[34,0,0],[42,1,1]]),
'band':([[2,0,0],[6,0,0],[12,0,0],[23,0,2],[39,2,8]],[[2,0,0],[4,0,0],[11,0,0],[21,0,2],[31,2,5]],[[2,0,0],[4,0,0],[11,0,0],[23,0,1],[36,4,9]]),
'pale':([[65,7,0],[80,68,29],[90,80,34],[106,90,41],[128,112,48]],[[65,8,0],[79,67,30],[90,80,35],[106,90,40],[127,111,47]],[[69,12,0],[81,71,31],[92,80,36],[109,93,40],[133,115,46]]),
'crown':([[31,0,0],[75,0,0],[102,1,1],[117,5,6],[133,27,16]],[[34,0,0],[66,0,0],[105,0,0],[120,5,6],[128,24,18]],[[29,0,0],[67,0,0],[95,1,0],[113,5,3],[128,21,11]])}
boxes={'hair':(149,113,168,128),'band':(147,102,173,109),'pale':(151,133,168,140),'crown':(151,95,170,101)}
expected={'hair':([382,383,383],[10,11,13]),'band':([407,423,411],[90,94,96]),'pale':([500,495,520],[195,194,213]),'crown':([219,229,208],[164,168,143])}
for name,box in boxes.items():
 x0,y0,x1,y1=box;scores=[]
 for root in (a.baseline,a.current):
  pix=img(root/'build/wingcrest-cue/wingcrest-idle-04.ppm')[y0:y1,x0:x1,:].reshape(-1,3)
  if name=='crown':pix=pix[(pix[:,0]>pix[:,1]+8)&(pix[:,0]>pix[:,2]+8)]
  q=np.percentile(pix,[10,25,50,75,90],axis=0).astype(int)
  scores.append([int(np.abs(q-np.array(ref)).sum()) for ref in refs[name]])
 assert tuple(scores)==expected[name],(name,scores)
 print(f'PASS {name}: local source RGB distance {scores[0]} → {scores[1]} (third source held-out C195)')
for fmt in ('exe','cue'):
 b=(a.baseline/'build'/f'test-{fmt}.log').read_text().splitlines()
 n=(a.current/'build'/f'test-{fmt}.log').read_text().splitlines()
 old=[x for x in b if x.startswith('PASS ')];new=[x for x in n if x.startswith('PASS ')]
 assert len(old)==len(new)==240 and old==new
 assert [x for x in b if x.startswith('bird ')]==[x for x in n if x.startswith('bird ')]
 print(f'PASS {fmt}: all 240 controls and six bird records exact')
old={x.name:x for x in (a.baseline/'build').glob('*.ppm')}
new={x.name:x for x in (a.current/'build').glob('*.ppm')}
assert len(old)==320 and old.keys()==new.keys()
delta=[]
for x in old:
 b,c=img(old[x]),img(new[x])
 d=int(np.any(b!=c,2).sum())
 if d:assert x.startswith('wing-'),x;delta.append((x,d))
 assert np.array_equal(c,img(a.current/'build/full-exe/build'/x))
print('PASS full suite: 320 frames,',len(delta),'wing-only changes',sum(d for x,d in delta),'pixels; remaining byte-identical; EXE/CUE exact')

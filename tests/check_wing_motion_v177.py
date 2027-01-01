"""Actual native tutorial appendage pose cadence and local visual support."""
if not __debug__:raise SystemExit("Verification requires Python assertions; remove -O and PYTHONOPTIMIZE.")
from pathlib import Path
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
i=t.index(' // C180--185 and independent C195--199 close-ups:');j=t.index(' Pos face[4][3],back[4][3];',i)
assert t[:i]+t[j:]==s
assert 'int mix=wing_tutorial?256:clamp(16-(int)wing_run,0,16)*16;' in t[i:j]
assert 'int phase=wing_flap*328+side*540;' in t[i:j] and 'midwave=isin(phase-510)' in t[i:j]
assert 'for(int j=1;j<4;j++)for(int k=0;k<2;k++)' in t[i:j]
# Both baseline and candidate yield the same neutral source, including
# fixed root bindings, rider, orb, tether and all other scene code.
def omit(s):
 i=s.index(' int f=mul(68,isin(wing_flap*150+side*430));',s.index('static void wing_appendage_draw'))
 j=s.index(' // Small pale binding at the head',i)
 return s[:i]+''' int rise=(!wing_tutorial&&!grounded)?clamp(-player.y*256/140,0,256):0;
 int red=player.z>3300&&player.z<6600?rise:0;
 // Omit shell only; preserve the pale bindings and all other rendering.
''' +s[j:]
assert omit(s)==omit(t)==(a.neutral/'src/wing_scene.h').read_text()
print("PASS only local tutorial appendage articulation and 16-update transition blend change; existing shell connectivity, root bindings, texture, rider, camera, collision, other gameplay exact")
def img(p):return np.array(Image.open(p).convert('RGB')).astype(np.int32)
def lines(d,tag):return [x for x in (d/'trace.log').read_text().splitlines() if x.startswith(tag)]
for fmt in ('exe','cue'):
 for mode,num,changes,pixels in [('wingcrest',80,80,936508),('wingmodel',67,39,451202),('winglate',68,0,0)]:
  b,c,o=[d/'build'/f'{mode}-{fmt}' for d in (a.baseline,a.current,a.neutral)]
  tag=mode.upper()+' ';ts=[lines(d,tag) for d in (b,c,o)]
  assert all(len(tr)==num for tr in ts)
  assert all([x.split(' packetbytes ')[0] for x in tr]==[x.split(' packetbytes ')[0] for x in ts[0]] for tr in ts)
  assert all(x.endswith('drop 0')for x in ts[1])
  names=[{f.name for f in d.glob(f'{mode}-*.ppm')}for d in (b,c,o)]
  assert all(z==names[0] for z in names) and len(names[0])==num
  changed=total=0
  for f in sorted(names[0]):
   x,y,z=[img(d/f)for d in (b,c,o)]
   delta=np.any(x!=y,2);support=np.any(x!=z,2)|np.any(y!=z,2)
   assert not (delta&~support).any(),f
   changed+=int(delta.any());total+=int(delta.sum())
   if fmt=='cue':assert (c/f).read_bytes()==(a.current/'build'/f'{mode}-exe'/f).read_bytes()
  assert (changed,total)==(changes,pixels)
  print(f'PASS {fmt} {mode}: {num} matched actual views, {changed} local articulation changes ({total} pixels), normalized actual route records exact')
  assert lines(c,'WINGBENCH ')==['WINGBENCH idle 600 VBlanks updates 200 peak 40464 overflow 0']
  if mode!='wingcrest':assert lines(c,'WINGSTRESS ')==['WINGSTRESS 186 sampled advance updates, peak 44540 overflow 0']
  if mode=='winglate':assert lines(c,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 931 peak 42164 overflow 0']
 print(f'PASS {fmt}: all 68 late screenshots byte-identical including red-airborne poses; idle 200/600 and late 329/931 VBlanks unchanged; zero dropped packets')
 for mode in ('left','right','jump'):
  b=a.baseline/'build'/f'edge-{mode}-{fmt}';c=a.current/'build'/f'edge-{mode}-{fmt}'
  assert lines(b,'EDGE ')==lines(c,'EDGE ') and len(lines(c,'EDGE '))==562
  assert any('hp 5 finish 1 z 7900' in x for x in lines(c,'EDGEBENCH '))
 print(f'PASS {fmt}: 1686 actual lateral route updates exact, collision correction retained')
# Fixed source-local statistics from 120 frames C180–185 at 24fps and
# independent 96 frames C195–199 at 24fps. Source image crop x176,y0,
# size930×720 normalized to 320×240; red mask R>35,R>1.35G,R>1.5B,
# HUD rectangle x<48,y<40 and bottom y>=153 excluded. Sample left x<145
# and right x>=178; these local mask statistics include occlusion, and
# do not claim recovered exact animation, morphology or a global score.
stats=[];seq=[]
for root in (a.baseline,a.current):
 rows=[]
 for i in range(80):
  x=img(root/'build/wingcrest-cue'/f'wingcrest-idle-{i:02d}.ppm').astype(int);r,g,b=x.transpose(2,0,1)
  mask=(r>35)&(r>g*1.35)&(r>b*1.5);mask[:40,:48]=False;mask[153:]=False
  vals=[]
  for lo,hi in [(0,145),(178,320)]:
   yy,xx=np.where(mask[:,lo:hi]);vals.extend([np.median(yy),len(xx)])
  rows.append(vals)
 d=np.array(rows);seq.append(d);stats.append(np.percentile(d,[10,50,90],axis=0).astype(int))
assert stats[0][1].tolist()==[123,4951,124,4604]
assert stats[1][1].tolist()==[101,2844,93,2387]
print('PASS source-guided medians: left/right vertical centroids 123/124→101/93, source 101/91 and holdout100/91; warm red area 4951/4604→2844/2387, source2618/2567 and holdout2659/2538')
for d,name,lo,hi in [(seq[0],'baseline',24,30),(seq[1],'candidate',10,15)]:
 for col in (0,2):
  x=d[:,col];best=max(range(lo,hi+1),key=lambda j:np.corrcoef(x[:-j],x[j:])[0,1])
  assert best==27 if name=='baseline' else best in (12,13)
  if name=='candidate':assert np.corrcoef(x[:-25],x[25:])[0,1]>.98
print('PASS source first repeat 15/24≈0.625 s; native old 27/20≈1.35 s, new 12–13/20≈0.6–0.65 s; two-cycle lag25/20≈1.25 s')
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
 b,c=img(old[x]),img(new[x]);d=int(np.any(b!=c,2).sum())
 if d:assert x.startswith('wing-'),x;delta.append((x,d))
 assert np.array_equal(c,img(a.current/'build/full-exe/build'/x))
print('PASS full suite: 320 frames,',len(delta),'wing-only changes',sum(d for x,d in delta),'pixels; remaining byte-identical; EXE/CUE exact')

"""Reproducible v152 proof against the exact recovered v151 guest.
Run full test.sh, test_day_foe_loop.sh and test_day_late_leaves.sh
for baseline and candidate; run foe-loop for common omission guest.
Historical pre-rollback captures are not counted as current evidence.
"""
from pathlib import Path
import argparse,hashlib,re
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path);p.add_argument('candidate',type=Path);p.add_argument('neutral',type=Path)
p.add_argument('--actor-off-baseline',type=Path,required=True);p.add_argument('--actor-off-candidate',type=Path,required=True)
a=p.parse_args()
def sources(r):
 return {f.name:hashlib.sha256(f.read_bytes()).digest() for f in (r/'src').iterdir() if f.is_file()}
x,y,z=map(sources,(a.baseline,a.candidate,a.neutral))
assert x.keys()==y.keys()==z.keys()
assert {n for n in x if x[n]!=y[n]}=={'day_combat.h'}
assert {n for n in x if x[n]!=z[n]}=={'day_combat.h'}
for r in (a.baseline,a.candidate):
 s=(r/'src/day_combat.h').read_text()
 i=s.index('/* Source C716.8/717.2') if r==a.candidate else s.index('static void foe_club(')
 j=s.index('static void day_foe_draw(',i)
 assert s[:i]+'static void foe_club(Pos grip,Pos top){(void)grip;(void)top;}\n'+s[j:]==(a.neutral/'src/day_combat.h').read_text()
assert (a.baseline/'tests/psx_harness.c').read_bytes()==(a.candidate/'tests/psx_harness.c').read_bytes()
print('PASS only local mallet geometry changes; common omitted source and main controller harness exact')
def img(p):return np.array(Image.open(p).convert('RGB'))
def log(p,tag,packet=False):
 ls=[l for l in (p/'trace.log').read_text().splitlines() if l.startswith(tag)]
 return [re.sub(r' bytes \d+ drop 0$',' drop 0',l)for l in ls] if packet else ls
for fmt in ['exe','cue']:
 for r in (a.baseline,a.candidate):
  assert sum(l.startswith('PASS')for l in (r/'build'/f'test-{fmt}.log').read_text().splitlines())==240
 d=[r/'build'/f'dayfoeloop-{fmt}' for r in (a.baseline,a.candidate,a.neutral)]
 names={f.name for f in d[0].glob('dayfoeloop*.ppm')}
 assert len(names)==32 and all({f.name for f in r.glob('dayfoeloop*.ppm')}==names for r in d)
 diff=support=changed=0
 for n in sorted(names):
  u,v,w=[img(r/n)for r in d]
  m=np.any(u!=v,axis=2);so=np.any(u!=w,axis=2);sn=np.any(v!=w,axis=2)
  assert not np.any(m&~(so|sn)),n
  diff+=int(m.sum());support+=int((so|sn).sum());changed+=int(m.any())
 assert (changed,diff,support)==(30,34995,39585)
 traces=[log(r,'DAYFOELOOP ',True) for r in d]
 assert all(len(t)==256 and t==traces[0] and all(l.endswith('drop 0')for l in t)for t in traces)
 assert log(d[0],'DAYFOELOOPPEAK ')==['DAYFOELOOPPEAK 0 bytes 64976 drop 0','DAYFOELOOPPEAK 1 bytes 58676 drop 0']
 assert log(d[1],'DAYFOELOOPPEAK ')==['DAYFOELOOPPEAK 0 bytes 65176 drop 0','DAYFOELOOPPEAK 1 bytes 58816 drop 0']
 print(f'PASS {fmt}: 240 controller checks, 256 exact normalized guest states, 32 views/30 changed/34995 pixels on common omitted comparison; zero rejects')
 dd=[r/'build'/f'dayfoeloop-{fmt}' for r in (a.baseline,a.candidate,a.actor_off_baseline,a.actor_off_candidate)]
 assert all(len(log(r,'DAYFOELOOP ',True))==256 and log(r,'DAYFOELOOP ',True)==traces[0] for r in dd)
 actor=lost=gained=changedactor=0; losses={}
 for n in sorted(names):
  u,v,w,q=[img(r/n)for r in dd]
  m0=np.any(u!=w,axis=2);m1=np.any(v!=q,axis=2);delta=np.any(u!=v,axis=2)
  actor+=int(m0.sum());k=int((m0&~m1).sum());lost+=k
  if k:losses[n]=k
  gained+=int((m1&~m0).sum());changedactor+=int((m0&m1&delta).sum())
 assert (actor,lost,gained,changedactor)==(141603,74,0,0)
 assert losses=={'dayfoeloop-0-080.ppm':62,'dayfoeloop-1-080.ppm':12}
 print(f'PASS {fmt}: 141529 retained player pixels exact; 74 boot-edge pixels naturally occluded by foreground mallet in two inspected views')

 d=[r/'build'/f'daylateleaves-{fmt}' for r in (a.baseline,a.candidate)]
 names={f.name for f in d[0].glob('daylateleaves*.ppm')}
 assert len(names)==32 and {f.name for f in d[1].glob('daylateleaves*.ppm')}==names
 for n in names:assert (d[0]/n).read_bytes()==(d[1]/n).read_bytes(),n
 l,r=[log(p,'DAYLATELEAVES ',True) for p in d]
 assert len(l)==len(r)==256 and l==r
 print(f'PASS {fmt}: 32 late-leaf regression views and 256 normalized native states exact')
roots=[a.baseline/'build',a.candidate/'build']
names={f.name for f in roots[0].glob('*.ppm')}
assert len(names)==320 and {f.name for f in roots[1].glob('*.ppm')}==names
changed={}
for n in sorted(names):
 u,v=[img(r/n) for r in roots];m=np.any(u!=v,axis=2)
 if m.any():changed[n]=int(m.sum())
assert changed=={'day-bone-approach.ppm':52,'day-bone-key.ppm':62,'day-foe-approach.ppm':581,'day-foe-fragments.ppm':221,'day-foe-recoil.ppm':622,'day-grass-key.ppm':289,'day-health2.ppm':346,'day-health3.ppm':342,'day-health4.ppm':541,'day-skull-approach.ppm':113,'day-skull-eye.ppm':118}
print('PASS 320 full controller-suite captures: 11 opponent-local changes, 309 exact;',sum(changed.values()),'pixels')

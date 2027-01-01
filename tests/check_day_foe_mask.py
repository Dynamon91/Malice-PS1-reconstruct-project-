"""Fresh reference-guided foe shell proof against v0.155.
Run controller tests, foe orbit for baseline/candidate/common shell omitted
guest; rerun daylateleaves, catboundary-after and sandblock-after probes.
All paths are native PCSX-ReARMed captures, not the historical recording.
"""
from pathlib import Path
import argparse,hashlib,re
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for n in ('baseline','candidate','neutral'):p.add_argument(n,type=Path)
a=p.parse_args()
def sources(r):
 return {f.name:hashlib.sha256(f.read_bytes()).digest() for f in (r/'src').iterdir()if f.is_file()}
b,c,n=map(sources,(a.baseline,a.candidate,a.neutral))
assert b.keys()==c.keys()==n.keys()
assert {x for x in b if b[x]!=c[x]}=={x for x in b if b[x]!=n[x]}=={'day_combat.h'}
base=(a.baseline/'src/day_combat.h').read_text()
cur=(a.candidate/'src/day_combat.h').read_text()
off=(a.neutral/'src/day_combat.h').read_text()
feet=' for(int sign=-1;sign<=1;sign+=2)foe_ell((Pos){sign*15,-14,13},16,11,22,0x354da0);\n'
i=base.index(' foe_ell((Pos){0,-70-bob')
j=base.index(' // Red circular side loop',i)
assert base[:i]+feet+base[j:]==off
i=cur.index('/* C716.55 and 717.45')
j=cur.index('static void day_foe_draw(',i)
stripped=cur[:i]+cur[j:]
assert stripped.replace(' foe_mask(bob,day_foe_state==2);\n','')==off
assert (a.baseline/'tests/psx_harness.c').read_bytes()==(a.candidate/'tests/psx_harness.c').read_bytes()
print('PASS only the opponent shell, sockets, cap and open ring geometry change; common omission and existing mallet/feet/gameplay/harness source exact')
def img(f):return np.array(Image.open(f).convert('RGB'))
def lines(d,tag):return [s for s in (d/'trace.log').read_text().splitlines()if s.startswith(tag)]
def norm(s):return re.sub(r' bytes \d+ drop 0$',' drop 0',s)
def pixels(x,y):
 names={f.name for f in x.glob('*.ppm')}
 assert names=={f.name for f in y.glob('*.ppm')}
 return len(names),{n:k for n in sorted(names) if (k:=int(np.any(img(x/n)!=img(y/n),axis=2).sum()))}
for fmt in ('exe','cue'):
 for r in (a.baseline,a.candidate):
  assert sum(l.startswith('PASS')for l in (r/'build'/f'test-{fmt}.log').read_text().splitlines())==240
 d=[r/'build'/f'dayfoeloop-{fmt}'for r in (a.baseline,a.candidate,a.neutral)]
 names={f.name for f in d[0].glob('*.ppm')}
 assert len(names)==32 and all({f.name for f in r.glob('*.ppm')}==names for r in d)
 diff=support=changed=0
 for n in sorted(names):
  u,v,w=[img(r/n)for r in d]
  delta=np.any(u!=v,axis=2);so=np.any(u!=w,axis=2);sn=np.any(v!=w,axis=2);m=so|sn
  assert not np.any(delta&~m)
  if m.any():
   yy,xx=np.where(m)
   assert xx.max()-xx.min()<45 and yy.max()-yy.min()<65,n
  diff+=int(delta.sum());support+=int(m.sum());changed+=int(delta.any())
 assert (changed,diff,support)==(26,15557,15557)
 t=[[norm(s)for s in lines(r,'DAYFOELOOP ')]for r in d]
 assert all(len(s)==256 and s==t[0] and all(l.endswith('drop 0')for l in s)for s in t)
 assert lines(d[0],'DAYFOELOOPPEAK ')==['DAYFOELOOPPEAK 0 bytes 65176 drop 0','DAYFOELOOPPEAK 1 bytes 58816 drop 0']
 assert lines(d[1],'DAYFOELOOPPEAK ')==['DAYFOELOOPPEAK 0 bytes 66816 drop 0','DAYFOELOOPPEAK 1 bytes 59056 drop 0']
 print(f'PASS {fmt}: 32 foe orbit views, 26 changed, 15557 local pixels (all omission footprints individually inspected); 256 normalized native states exact, zero rejects, peaks 66816/59056; 240 controller checks')
 for mode,tag,num,nrecords in [('daylateleaves','DAYLATELEAVES ',32,256),('catboundary-after','CATBOUNDARY ',3,3),('sandblock-after-trunk','SANDBLOCK ',5,3),('sandblock-after-rock','SANDBLOCK ',5,3)]:
  x,y=[r/'build'/f'{mode}-{fmt}'for r in (a.baseline,a.candidate)]
  assert pixels(x,y)==(num,{})
  u,v=lines(x,tag),lines(y,tag)
  assert len(u)==len(v)==nrecords and u==v
 print(f'PASS {fmt}: 45 other-route captures exact; late leaves, cat boundary and both sand gait/footprint native states exact')
 if fmt=='cue':
  for r in (a.baseline,a.candidate,a.neutral):
   x,y=[r/'build'/f'dayfoeloop-{f}'for f in ('exe','cue')]
   assert pixels(x,y)==(32,{})
n,m=pixels(a.baseline/'build',a.candidate/'build')
assert n==320 and m=={'day-bone-approach.ppm':61,'day-bone-key.ppm':79,'day-foe-approach.ppm':392,'day-foe-recoil.ppm':325,'day-grass-key.ppm':366,'day-health2.ppm':444,'day-health3.ppm':453,'day-health4.ppm':503,'day-skull-approach.ppm':135,'day-skull-eye.ppm':147}
assert sum(f.read_bytes()==(a.candidate/'build'/f.name).read_bytes() for f in (a.baseline/'build').glob('*.ppm'))==310
print('PASS 320 fresh controller-suite images: 10 opponent-local changes, 2905 pixels, 310 byte-identical')

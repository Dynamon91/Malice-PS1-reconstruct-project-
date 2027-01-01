"""Fresh native proof of blocked grounded gait/footprint correction."""
from pathlib import Path
import argparse,hashlib,re
import numpy as np
from PIL import Image
p=argparse.ArgumentParser();p.add_argument('baseline',type=Path);p.add_argument('candidate',type=Path);a=p.parse_args()
def src(r):return {f.name:hashlib.sha256(f.read_bytes()).digest() for f in (r/'src').iterdir()if f.is_file()}
b,c=map(src,(a.baseline,a.candidate));assert b.keys()==c.keys() and {n for n in b if b[n]!=c[n]}=={'sand_scene.h'}
assert (a.baseline/'tests/psx_harness.c').read_bytes()==(a.candidate/'tests/psx_harness.c').read_bytes()
def images(x,y,pattern='*.ppm'):
 n={f.name for f in x.glob(pattern)};assert n=={f.name for f in y.glob(pattern)}
 result={}
 for name in sorted(n):
  u=np.array(Image.open(x/name));v=np.array(Image.open(y/name));m=int(np.any(u!=v,axis=2).sum())
  if m:result[name]=m
 return len(n),result
def logs(d,tag):return [l for l in (d/'trace.log').read_text().splitlines()if l.startswith(tag)]
def norm(l):return re.sub(r' polys \d+$',' polys <work>',re.sub(r' bytes \d+ drop 0$',' bytes <work> drop 0',l))
r=a.candidate/'build'
for fmt in ('exe','cue'):
 for root in (a.baseline,a.candidate):
  assert sum(l.startswith('PASS')for l in (root/'build'/f'test-{fmt}.log').read_text().splitlines())==240
 for obj,x,z,rx,rz in [('trunk',430,3460,220,3460),('rock',0,3890,0,3680)]:
  d=[r/f'sandblock-{mode}-{obj}-{fmt}'for mode in ('before','after')]
  for i,q in enumerate(d):
   want=[f'SANDBLOCK touch x {x} y 0 z {z} feet 9',f'SANDBLOCK hold x {x} y 0 z {z} collisions 35 prints {0 if i else 5} moving {0 if i else 35} idle {35 if i else 0}',f'SANDBLOCK retreat x {rx} y 0 z {rz} prints 3']
   assert logs(q,'SANDBLOCK ')==want
   assert logs(q,'PASS SANDBLOCK ')==['PASS SANDBLOCK grounded stationary gait and footprint check']
   ref=r/f'sandblock-{"after" if i else "before"}-{obj}-exe'
   assert images(ref,q,'sandblock*.ppm')==(5,{})
  n,diff=images(*d,'sandblock*.ppm');assert n==5
  expected={'trunk':{'sandblock-hold-10.ppm':1018,'sandblock-hold-22.ppm':1115,'sandblock-hold-34.ppm':1136,'sandblock-retreat.ppm':666,'sandblock-touch.ppm':1139},'rock':{'sandblock-hold-10.ppm':848,'sandblock-hold-22.ppm':892,'sandblock-hold-34.ppm':1012,'sandblock-retreat.ppm':550,'sandblock-touch.ppm':1006}}
  assert diff==expected[obj]
  print(f'PASS {fmt} {obj}: 35 stationary collisions unchanged, phantom prints 5→0, gait active 35→0; retreat210 and3 actual stamps preserved')
 for mode,tag,num in [('dayfoeloop','DAYFOELOOP ',32),('daylateleaves','DAYLATELEAVES ',32),('catboundary-after','CATBOUNDARY ',3),('sandtrunkcollision-after','SANDTRUNK ',3)]:
  d=[q/'build'/f'{mode}-{fmt}'for q in (a.baseline,a.candidate)]
  assert logs(d[0],tag)==logs(d[1],tag)
  expected={'sandtrunkcollision-retreat.ppm':837,'sandtrunkcollision-walk.ppm':1024} if mode=='sandtrunkcollision-after' else {}
  assert images(*d)==(num,expected)
 counts=[]
 for mode,tag,views,records,workdiff,changed,pixels in [('sandplant','SANDPLANT',23,23,7,3,6036),('sandrock','SANDROCK',21,279,0,1,1058),('sandlight','SANDLIGHT',25,283,76,11,3730),('sandrocklate','SANDROCKLATE',12,12,2,2,978)]:
  d=[q/'build'/f'{mode}-{fmt}'for q in (a.baseline,a.candidate)]
  n,m=images(*d);assert (n,len(m),sum(m.values()))==(views,changed,pixels)
  l,s=[logs(q,tag)for q in d];assert len(l)==len(s)==records
  diff=[(u,v)for u,v in zip(l,s)if u!=v];assert len(diff)==workdiff and all(norm(u)==norm(v)for u,v in diff)
  assert logs(d[0],'PASS '+tag)==logs(d[1],'PASS '+tag)
  counts.append((views,records,changed,pixels,workdiff))
 sums=tuple(sum(v[i]for v in counts)for i in range(5));assert sums==(81,597,17,11802,85)
 print(f'PASS {fmt}: 67 other-area/earlier collision views exact; early trunk collision state exact (2 intended gait phase changes); Area7 81/17 changed11802,597 state records exact modulo85 render-work counters, same benchmark and zero drops; 240 each')
d=[q/'build'for q in (a.baseline,a.candidate)];n,m=images(*d)
assert n==320 and m=={'sand-late-lamp.ppm':431,'sand-late-rock-edge.ppm':983,'sand-late-shelf.ppm':151,'sand-late-wall.ppm':326,'sand-limit.ppm':23,'sand-plant.ppm':2182,'sand-ramp.ppm':1091,'sand-rock-edge.ppm':1090}
print('PASS 320 full controller-suite captures: 8 local gait/footprint changes, 6277 pixels;312 unchanged')

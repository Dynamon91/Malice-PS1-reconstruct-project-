#!/usr/bin/env python3
"""Verify clearance from three decorative columns without changing the route."""
from pathlib import Path
import hashlib,sys,re
import numpy as np
from PIL import Image
old,new,omit,diagold,diagnew=map(Path,sys.argv[1:6])
def files(p):return {f.name:hashlib.sha256(f.read_bytes()).digest()for f in(p/'src').iterdir()if f.is_file()}
a,b,c=map(files,(old,new,omit))
assert a.keys()==b.keys()==c.keys() and {n for n in a if a[n]!=b[n]}=={'moon_scene.h'}
def strip(p):
 s=(p/'src/moon_scene.h').read_text();i=s.index('/* C1560 shows dark carved vertical masonry');j=s.index('static void moon_ruin_route',i)
 s=s[:i]+s[j:];t=' moon_ruin_pillar(-930,0,2435);moon_ruin_pillar(-270,-35,2435);moon_ruin_pillar(205,-55,2045);';assert s.count(t)==1
 return s.replace(t,' /* diagnostic omit only the three carved pillars */')
assert strip(old)==strip(new)==(omit/'src/moon_scene.h').read_text()
s=(new/'src/moon_scene.h').read_text()
assert 'z+=side>0?56:-78;' in s and 'box(x,h+20,z,42,20,42,0x243b2c);' in s
print('PASS only the decorative column draw helper changes; common omitted source and actual support/collision logic exact')
def d(q,m,f):return q/'build'/f'{m}-{f}'
def cap(p):return {f.name:f for f in(p/'build').glob('*.ppm')}
def pic(p):return np.array(Image.open(p).convert('RGB'))
def lines(p):return [l for l in(p/'trace.log').read_text().splitlines()if l.startswith(('PASS','BIRD','bird ','FLY','RUINPACKET','RUINSUMMARY','PILLARALL '))]
def norm(l):return re.sub(r' bytes \d+| peak \d+','',l)
def poses(p):return [re.sub(r' frame \d+','',l)for l in(p/'trace.log').read_text().splitlines()if l.startswith('PILLARALL ')]
def contact(p):
 s=(p/'trace.log').read_text();a=[tuple(map(int,x))for x in re.findall(r'PILLARCONTACT \S+ \d+ actual vertices (\d+) feet (\d+) hair (\d+) max depth (\d+)',s)]
 z=[tuple(map(int,x))for x in re.findall(r'PILLARENV \S+ \d+ nearest plane (-?\d+) below floor (-?\d+)',s)]
 assert len(a)==72 and 'PASS PILLARALL' in s
 return a,z
for fmt in ('exe','cue'):
 for mode,count,changed,px,s0,s1 in [('full',320,6,41682,20296,30718),('moonruin2',227,30,208441,124627,148637),('moonpillarallfast',72,72,748228,383068,560866)]:
  roots=[d(p,mode,fmt)for p in(old,new,omit)];a,b,c=map(cap,roots);assert a.keys()==b.keys()==c.keys() and len(a)==count
  ls=list(map(lines,roots));assert [norm(x)for x in ls[0]]==[norm(x)for x in ls[1]]==[norm(x)for x in ls[2]]
  if mode=='full':assert sum(l.startswith('PASS')for l in ls[0])==240
  if mode=='moonruin2':
   packets=[l for l in ls[1]if l.startswith('RUINPACKET')];assert len(packets)==384 and all(l.endswith('drop 0')for l in packets)
   summaries=[l for l in ls[1]if l.startswith('RUINSUMMARY')];assert len(summaries)==3 and all(l.endswith('overflow 0')for l in summaries)
   print(fmt,'packet summary:',*summaries,sep='\n')
  if mode=='moonpillarallfast':
   probe=[l for l in ls[1]if l.startswith('PILLARALL ')];assert len(probe)==72 and all(l.endswith('drop 0')for l in probe)
  n=total=area0=area1=0
  for name in sorted(a):
   u,v,z=[pic(t[name])for t in(a,b,c)];diff=np.any(u!=v,2);m0=np.any(u!=z,2);m1=np.any(v!=z,2)
   assert not np.any(diff&~(m0|m1)),name
   if diff.any():assert name.startswith(('moon-','moonruin-','pillarall-')),name
   n+=int(diff.any());total+=int(diff.sum());area0+=int(m0.sum());area1+=int(m1.sum())
  assert (n,total,area0,area1)==(changed,px,s0,s1)
  print(fmt,mode,'PASS exact controller/normalized packet records;',count,'native views;',n,'changed',total,'pixels; common pillar/support render contributions',area0,'->',area1)
 # Diagnostic instrumentation independent from retail and separately compiled.
 da,db=[d(p,'moonpillarallfast',fmt)for p in (diagold,diagnew)]
 assert poses(da)==poses(db)==poses(d(new,'moonpillarallfast',fmt))
 before,_=contact(da);after,env=contact(db)
 assert sum(x[0]>0 for x in before)==61 and sum(x[0]for x in before)==19556
 assert sum(x[1]for x in before)==9297 and sum(x[2]for x in before)==7171 and max(x[3]for x in before)==45
 assert all(x==(0,0,0,0)for x in after)
 assert len(env)==72 and sum(x[0]==-32768 for x in env)==2 and max(x[0]for x in env)==-5 and max(x[1]for x in env)==-1
 # Two stationary orbit frames did not emit an envelope sample. Recheck
 # at a nearby angle with the same root; no claim of the same yaw.
 close=d(diagnew,'moonpillarallnearangle',fmt);near,env2=contact(close)
 assert all(x==(0,0,0,0)for x in near) and len(env2)==72 and all(x[0]!=-32768 for x in env2)
 assert max(x[0]for x in env2)==-5 and max(x[1]for x in env2)==-1
 roots=lambda p:[re.sub(r' frame \d+| yaw \d+','',l)for l in(p/'trace.log').read_text().splitlines()if l.startswith('PILLARALL ')]
 assert roots(db)==roots(close)
 print(fmt,'PASS diagnostic 61/72 poses (19556 repeated vertex calls; 9297 feet,7171 hair; max depth45) -> 0/72. 70 original envelope samples and all 72 measured with nearby-angle recheck: clearance >=5, above corbel >=21.')
for mode in ('full','moonruin2','moonpillarallfast'):
 a,b=[cap(d(new,mode,f))for f in('exe','cue')];assert a.keys()==b.keys() and all(a[n].read_bytes()==b[n].read_bytes()for n in a);print(mode,'EXE/CUE exact',len(a))

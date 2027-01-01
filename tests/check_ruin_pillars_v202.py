#!/usr/bin/env python3
"""Check carved column shape, ordered render, and existing platform routes."""
from pathlib import Path
import hashlib,sys,re
import numpy as np
from PIL import Image
old,new,omit=map(Path,sys.argv[1:4])
def files(p):return {f.name:hashlib.sha256(f.read_bytes()).digest()for f in(p/'src').iterdir()if f.is_file()}
a,b,c=map(files,(old,new,omit));assert a.keys()==b.keys()==c.keys() and {n for n in a if a[n]!=b[n]}=={'moon_scene.h'} and {n for n in b if b[n]!=c[n]}=={'moon_scene.h'}
def strip(p,which):
 s=(p/'src/moon_scene.h').read_text();i=s.index('static void moon_ruin_pillar(' if which=='old' else '/* C1560 shows dark carved vertical masonry');j=s.index('static void moon_ruin_route',i)
 s=s[:i]+s[j:];t=' moon_ruin_pillar(-930,0,2435);moon_ruin_pillar(-270,-35,2435);moon_ruin_pillar(205,-55,2045);';assert s.count(t)==1
 return s.replace(t,' /* diagnostic omit only the three carved pillars */')
assert strip(old,'old')==strip(new,'new')==(omit/'src/moon_scene.h').read_text()
assert 'const short dy[RINGS]={0,-12,-52,-135,-225,-237,-263}'in(new/'src/moon_scene.h').read_text()
assert 'const short w[RINGS]={45,45,30,28,28,30,38}'in(new/'src/moon_scene.h').read_text()
# Confirm the tapered pillar never expands beyond the old base, shaft, cap
# square envelopes; only the visual render helper differs.
dy=(0,-12,-52,-135,-225,-237,-263);w=(45,45,30,28,28,30,38)
for j in range(len(dy)-1):
 for y in range(dy[j+1]+1,dy[j]+1):
  r=w[j]+(w[j+1]-w[j])*(dy[j]-y)/(dy[j]-dy[j+1])
  assert r<=(45 if y>-52 else 30 if y>-237 else 38)
print('PASS common omitted source identical; pillar shape stays inside earlier envelope; physical floor, other source and all texture atlases unchanged')
def p(root,m,f):return root/'build'/f'{m}-{f}'
def cap(p):return {f.name:f for f in(p/'build').glob('*.ppm')}
def pic(p):return np.array(Image.open(p).convert('RGB'))
def lines(p):return [l for l in(p/'trace.log').read_text().splitlines()if l.startswith(('PASS','BIRD','bird ','FLY','RUINPACKET','RUINSUMMARY','PILLAR '))]
def norm(l):return re.sub(r' bytes \d+| peak \d+','',l)
for fmt in ('exe','cue'):
 for mode,count,changed,px,s0,s1,ex in [('full',320,6,22232,22232,20296,38),('moonruin2',227,30,135511,136306,124627,127),('moonpillarprobe',222,26,145326,145393,131652,1144)]:
  roots=[p(q,mode,fmt)for q in(old,new,omit)];a,b,c=map(cap,roots);assert a.keys()==b.keys()==c.keys() and len(a)==count
  ls=list(map(lines,roots));assert [norm(x)for x in ls[0]]==[norm(x)for x in ls[1]]==[norm(x)for x in ls[2]]
  if mode=='full':assert sum(l.startswith('PASS')for l in ls[0])==240
  if mode=='moonruin2':
   packets=[l for l in ls[1]if l.startswith('RUINPACKET')];assert len(packets)==384 and all(l.endswith('drop 0')for l in packets)
   summaries=[l for l in ls[1]if l.startswith('RUINSUMMARY')];assert len(summaries)==3 and all(l.endswith('overflow 0')for l in summaries)
   print(fmt,'packet summary:',*summaries,sep='\n')
  if mode=='moonpillarprobe':
   probe=[l for l in ls[1]if l.startswith('PILLAR ')];assert len(probe)==24 and all(l.endswith('drop 0')for l in probe)
   assert any('blocked' in l for l in probe) and any('retreat' in l for l in probe)
  n=total=area0=area1=newonly=0
  for name in sorted(a):
   u,v,z=[pic(t[name])for t in(a,b,c)];diff=np.any(u!=v,2);m0=np.any(u!=z,2);m1=np.any(v!=z,2)
   assert not np.any(diff&~(m0|m1)),name
   if diff.any():assert name.startswith(('moon-','moonruin-','moonpillar-')),name
   n+=int(diff.any());total+=int(diff.sum());area0+=int(m0.sum());area1+=int(m1.sum());newonly+=int((m1&~m0).sum())
  assert (n,total,area0,area1,newonly)==(changed,px,s0,s1,ex)
  print(fmt,mode,'PASS exact controller/normalized packet records;',count,'native views;',n,'changed',total,'pixels; common pillar omission visible contribution',area0,'->',area1,'new-only',newonly)
for mode in ('full','moonruin2','moonpillarprobe'):
 a,b=[cap(p(new,mode,f))for f in('exe','cue')];assert a.keys()==b.keys() and all(a[n].read_bytes()==b[n].read_bytes()for n in a);print(mode,'EXE/CUE exact',len(a))

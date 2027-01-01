#!/usr/bin/env python3
"""Verify the independently authored normal-Alice fringe texture."""
from pathlib import Path
import hashlib,sys,re
import numpy as np
from PIL import Image
old,new,mark=map(Path,sys.argv[1:4])
def files(p):return {f.name:hashlib.sha256(f.read_bytes()).digest() for f in (p/'src').iterdir()if f.is_file()}
a,b,c=map(files,(old,new,mark));assert a.keys()==b.keys()==c.keys() and {n for n in a if a[n]!=b[n]}=={'day_alice_textures.h'} and {n for n in a if a[n]!=c[n]}=={'day_alice_textures.h'}
def words(p,n):
 s=(p/'src/day_alice_textures.h').read_text();m=re.search(fr'{n}\[4096\].*?\{{(.*?)\}};',s,re.S);return [int(x,16)for x in re.findall(r'0x[0-9a-fA-F]+',m.group(1))]
extra={543,546,608,672,734,737,801,863,992,1054,1118}
for n,expected in [('day_alice_face',618),('day_alice_blink',617),('day_bat_wood',0),('day_bat_metal',0)]:
 a,b,c=[words(p,n)for p in(old,new,mark)];changed={i for i,(x,y)in enumerate(zip(a,b))if x!=y}
 assert len(changed)==expected and all(8<=i//64<=22 and 8<=i%64<56 for i in changed)
 if expected:assert {i for i,(x,y)in enumerate(zip(a,c))if x!=y}==changed|extra and all(c[i]==0x7c1f for i in changed|extra)
 else:assert a==b==c
 print(n,'PASS changed words',len(changed))
def d(p,m,f):return p/'build'/f'{m}-{f}'
def cap(p):return {f.name:f for f in (p/'build').glob('*.ppm')}
def pic(p):return np.array(Image.open(p).convert('RGB')).astype(np.int32)
def lines(p):return [l for l in (p/'trace.log').read_text().splitlines() if l.startswith(('PASS','BIRD','bird ','FLY','HUMANEXACT','HUMANWALK'))]
for fmt in ('exe','cue'):
 for mode,count,changed,px in [('full',320,84,12495),('humanexact',149,43,3494),('humanwalk',172,64,7389)]:
  roots=[d(p,mode,fmt)for p in(old,new,mark)];a,b,c=map(cap,roots);assert a.keys()==b.keys()==c.keys() and len(a)==count
  ls=list(map(lines,roots));assert ls[0]==ls[1]==ls[2]
  if mode=='full':assert sum(l.startswith('PASS')for l in ls[0])==240
  if mode=='humanexact':assert sum(l.startswith('HUMANEXACT')for l in ls[0])==8
  if mode=='humanwalk':assert sum(l.startswith('HUMANWALK')for l in ls[0])==31
  n=total=0
  for name in sorted(a):
   u,v,z=[pic(t[name])for t in(a,b,c)];diff=np.any(u!=v,2);support=np.any(u!=z,2)
   assert not np.any(diff&~support),name
   n+=int(diff.any());total+=int(diff.sum())
   if name=='moon-final-zero.ppm':assert diff.sum()==171 and np.all(v[:,:,0][diff]>v[:,:,2][diff]+30)
  assert (n,total)==(changed,px)
  print(fmt,mode,'PASS exact controller records,',count,'paired actual native captures;',n,'changed',total,'pixels exclusively actual marker coverage')
for mode in ('full','humanexact','humanwalk'):
 a,b=[cap(d(new,mode,f))for f in('exe','cue')];assert a.keys()==b.keys() and all(a[n].read_bytes()==b[n].read_bytes()for n in a);print(mode,'EXE/CUE exact',len(a))

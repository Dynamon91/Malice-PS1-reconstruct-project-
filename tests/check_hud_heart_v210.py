#!/usr/bin/env python3
"""Verify six HUD states and isolate independently redrawn heart pixels."""
from pathlib import Path
import re,sys,hashlib
import numpy as np
from PIL import Image
old,new,diag=map(Path,sys.argv[1:4])
def files(p):return {f.name:hashlib.sha256(f.read_bytes()).digest()for f in (p/'src').iterdir()if f.is_file()}
a,b=map(files,(old,new));assert a.keys()==b.keys() and {n for n in a if a[n]!=b[n]}=={'day_health_texture.h'}
def words(p):
 s=(p/'src/day_health_texture.h').read_text();a=[int(x,16)for x in re.findall(r'0x[0-9a-fA-F]{4}',s)];out=[];i=0
 while i<len(a):
  t=a[i];i+=1;n=t&0x7fff;assert n
  if t&0x8000:out.extend([a[i]]*n);i+=1
  else:out.extend(a[i:i+n]);i+=n
 assert len(out)==12288
 return np.array(out,dtype=np.uint16).reshape(6,32,64)
a,b=map(words,(old,new))
assert np.array_equal(a[:,:,30:],b[:,:,30:]) and all(np.array_equal(b[0,:,:30],b[k,:,:30])for k in range(6)) and np.count_nonzero(a!=b)==3078
assert len({b[k].tobytes()for k in range(6)})==6
print('PASS 6 unique health states, 3078 changed heart words only, all 6528 non-heart glyph words exactly unchanged; other sources exact')
def d(root,m,f):return root/'build'/f'{m}-{f}'
def cap(p):return {f.name:f for f in (p/'build').glob('*.ppm')}
def pic(x):return np.array(Image.open(x).convert('RGB'))
def lines(p,tags):return [l for l in (p/'trace.log').read_text().splitlines() if l.startswith(tags)]
for f in ('exe','cue'):
 for mode,count in [('full',320),('moonhazard-pace',40),('moonhazardclose-pace',40)]:
  roots=[d(r,mode,f)for r in (old,new)];a,b=map(cap,roots);assert a.keys()==b.keys() and len(a)==count
  ls=[lines(p,('PASS','BIRD','bird ','FLY','HAZARD'))for p in roots];assert ls[0]==ls[1]
  if mode=='full':assert sum(l.startswith('PASS')for l in ls[1])==240
  else:
   assert sum(l.startswith('HAZARD ')for l in ls[1])==294
   assert all(int(v)==0 for l in ls[1] for v in re.findall(r'\b(?:drop|overflow) (\d+)',l))
  changed=px=0
  for n in sorted(a):
   u,v=[pic(t[n])for t in (a,b)];delta=np.any(u!=v,2);changed+=int(delta.any());px+=int(delta.sum())
   delta[11:43,18:48]=False;assert not delta.any(),n
  print(f,mode,'PASS exact trace,',count,'views;',changed,'changed;',px,'pixels only in heart HUD rectangle')
 p=d(diag,'moonload-vram',f)
 assert re.findall(r'HUDVRAM \S+ count (\d+) hash (\w+) bad (\d+) hashbad (\d+)',(p/'trace.log').read_text())==[(str(i),'c292826e','0','0')for i in range(1,4)]
 print(f,'PASS full 12288 HUD VRAM word readback on each of 3 actual loads; hash c292826e')
for mode in ('full','moonhazard-pace','moonhazardclose-pace'):
 a,b=[cap(d(new,mode,f))for f in('exe','cue')];assert a.keys()==b.keys() and all(a[n].read_bytes()==b[n].read_bytes() for n in a);print(mode,'EXE/CUE exact',len(a))

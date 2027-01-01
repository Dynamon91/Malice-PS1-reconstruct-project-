#!/usr/bin/env python3
"""Verify independently hand-shaped glyphs, actual 0–5 health state and heart preservation."""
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
assert np.array_equal(a[:,:,:30],b[:,:,:30]) and all(np.array_equal(b[0,:,:30],b[k,:,:30])for k in range(6)) and np.count_nonzero(a!=b)==2768
assert len({b[k].tobytes()for k in range(6)})==6
print('PASS 6 unique health states, 2768 changed glyph words only, all 5760 heart words exactly unchanged; other sources exact')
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
   delta[11:43,48:82]=False;assert not delta.any(),n
  print(f,mode,'PASS exact trace,',count,'views;',changed,'changed;',px,'pixels only in glyph HUD rectangle')
 # Independent live render recognition of every health numerator.
 zz=words(new);rgb=(np.stack([zz&31,(zz>>5)&31,(zz>>10)&31],3)*255/31).astype(int)
 for name,want in [('moon-final-zero.ppm',0),('fire-final-enter.ppm',1),('day-health2.ppm',2),('day-health3.ppm',3),('day-health4.ppm',4),('escort-entry.ppm',5)]:
  im=pic(d(new,'full',f)/'build'/name).astype(int)
  scores=[]
  for h in range(6):
   m=zz[h]!=0;m[:,:30]=False;m[:,43:]=False
   scores.append(min(np.abs(im[11+dy:43+dy,18+dx:82+dx][m]-rgb[h][m]).mean()for dx in range(-2,3)for dy in range(-2,3)))
  assert np.argmin(scores)==want and sorted(scores)[1]-min(scores)>20
  print(f,'actual rendered numeral',want,'best matching state, margin',round(sorted(scores)[1]-min(scores),2))
 p=d(diag,'moonload-vram',f)
 assert re.findall(r'HUDVRAM \S+ count (\d+) hash (\w+) bad (\d+) hashbad (\d+)',(p/'trace.log').read_text())==[(str(i),'b9d2cec2','0','0')for i in range(1,4)]
 print(f,'PASS full 12288 HUD VRAM word readback on each of 3 actual loads; hash b9d2cec2')
for mode in ('full','moonhazard-pace','moonhazardclose-pace'):
 a,b=[cap(d(new,mode,f))for f in('exe','cue')];assert a.keys()==b.keys() and all(a[n].read_bytes()==b[n].read_bytes() for n in a);print(mode,'EXE/CUE exact',len(a))

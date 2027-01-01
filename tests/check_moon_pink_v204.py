#!/usr/bin/env python3
"""Compare the actual native shell render, not a reconstruction fidelity score."""
from pathlib import Path
import re,sys,hashlib
import numpy as np
from PIL import Image
old,new,omit,diag=map(Path,sys.argv[1:5])
def files(p):return {f.name:hashlib.sha256(f.read_bytes()).digest()for f in (p/'src').iterdir()if f.is_file()}
a,b,c=map(files,(old,new,omit))
assert a.keys()==b.keys()==c.keys() and {n for n in a if a[n]!=b[n]}=={'moon_scene.h','moon_relief_texture.h'}
def strip(p):
 s=(p/'src/moon_scene.h').read_text();i=s.index('/* C1623/C1625:') if p==new else s.index('static void moon_pink_draw');j=s.index('static void moon_hazard_draw',i)
 return (s[:i]+s[j:]).replace(' moon_pink_draw();moon_hazard_draw();',' moon_hazard_draw();').replace('RECT r={960,256,64,64};LoadImage(&r,(const uint32_t*)moon_relief_pink_tex);','RECT r={960,256,32,32};LoadImage(&r,(const uint32_t*)moon_relief_tex);')
assert strip(old)==strip(new)==(omit/'src/moon_scene.h').read_text()
def words(p):return np.array([int(x,16) for x in re.findall(r'0x[0-9a-fA-F]{4}',(p/'src/moon_relief_texture.h').read_text())],dtype=np.uint16)
w=words(new).reshape(64,64);assert np.array_equal(w[:32,:32],words(old).reshape(32,32)) and not w[32:,:32].any()
print('PASS only the hanging shell draw/atlas changes; old relief 1024 words preserved; 2048 authored words, 1024 unused; gameplay code unchanged')
def p(root,m,f):return root/'build'/f'{m}-{f}'
def cap(d):return {f.name:f for f in (d/'build').glob('*.ppm')}
def pic(x):return np.array(Image.open(x).convert('RGB'))
def lines(d):return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith(('PASS','BIRD','bird ','FLY','MOONPINK','PINKPACKET','PINKSUMMARY','PINKCENTER','MOONLOAD','MOONPHASE'))]
def norm(l):return re.sub(r' bytes \d+| peak \d+','',l)
for f in ('exe','cue'):
 for mode,count in [('full',320),('moonpinknear',17),('moonpinkfast',17),('moonpinkcenter2',9)]:
  roots=[p(r,mode,f)for r in (old,new,omit)];a,b,c=map(cap,roots);assert a.keys()==b.keys()==c.keys() and len(a)==count
  ls=list(map(lines,roots));assert [norm(x)for x in ls[0]]==[norm(x)for x in ls[1]]==[norm(x)for x in ls[2]]
  if mode=='full':assert sum(l.startswith('PASS')for l in ls[0])==240
  if mode in ('moonpinknear','moonpinkfast'):
   packets=[l for l in ls[1]if l.startswith('PINKPACKET')];assert len(packets)==256 and all(l.endswith('drop 0')for l in packets)
   print(f,mode,*[l for l in ls[1] if l.startswith('PINKSUMMARY')],sep='\n')
  if mode=='moonpinkcenter2':
   assert any('root 1330 -55 2090' in l for l in ls[1])
   z=[l for l in ls[1]if l.startswith('PINKCENTER')];assert len(z)==63 and all(' hp 4 ' in l and l.endswith('drop 0') for l in z)
  n=px=0
  for name in sorted(a):
   u,v,z=[pic(t[name])for t in (a,b,c)];d=np.any(u!=v,2);m=np.any(u!=z,2)|np.any(v!=z,2)
   assert not (d&~m).any(),name
   n+=int(d.any());px+=int(d.sum())
  print(f,mode,'PASS exact normalized trace;',count,'native views;',n,'changed;',px,'pixels within actual shell omission footprint')
 a,b=[p(r,'moonload2',f) for r in (old,new)]
 assert lines(a)==lines(b);x,y=map(cap,(a,b));assert len(x)==9 and x.keys()==y.keys() and all(x[n].read_bytes()==y[n].read_bytes() for n in x)
 d=p(diag,'moonload-vram',f)
 assert re.findall(r'PINKVRAM \S+ count (\d+) hash (\w+) bad (\d+) adjacent (\d+)',(d/'trace.log').read_text())==[(str(i),'37818786','0','0')for i in range(1,4)]
 print(f,'PASS 3 loads identical timing; 9 unchanged screenshots; actual atlas and 8192 neighboring VRAM words exact on all 3 reads')
for m in ('full','moonpinknear','moonpinkfast','moonpinkcenter2','moonload2'):
 a,b=[cap(p(new,m,f))for f in ('exe','cue')];assert a.keys()==b.keys() and all(a[n].read_bytes()==b[n].read_bytes()for n in a)
 print(m,'EXE/CUE exact',len(a))

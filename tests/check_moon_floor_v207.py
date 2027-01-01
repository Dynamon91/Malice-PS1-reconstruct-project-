#!/usr/bin/env python3
"""Verify the local floor light field; core, sweep and contact remain unchanged."""
from pathlib import Path
import re,sys,hashlib
import numpy as np
from PIL import Image
old,new,omit=map(Path,sys.argv[1:4])
def files(p):return {f.name:hashlib.sha256(f.read_bytes()).digest()for f in (p/'src').iterdir()if f.is_file()}
a,b,c=map(files,(old,new,omit))
assert a.keys()==b.keys()==c.keys() and {n for n in a if a[n]!=b[n]}=={'moon_scene.h'}
def strip(p):
 s=(p/'src/moon_scene.h').read_text()
 if p==new:
  i=s.index('/* C1628 floor shows');j=s.index('static void moon_final_room',i);s=s[:i]+s[j:]
 i=s.index(' tpage=moon_chamber_page;ground_pass=1;',s.index('static void moon_final_room'));j=s.index(' ground_pass=0;texture_tint=0;tpage=old;',i);return s[:i]+s[j:]
assert strip(old)==strip(new)==(omit/'src/moon_scene.h').read_text()
print('PASS only chamber floor color sampling changes; all textures, geometry, core, sweep motion, collision and hit/end logic exactly preserved')
def p(root,m,f):return root/'build'/f'{m}-{f}'
def cap(d):return {f.name:f for f in (d/'build').glob('*.ppm')}
def pic(x):return np.array(Image.open(x).convert('RGB'))
def lines(d):return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith(('PASS','BIRD','bird ','FLY','HAZARD ','MOONLOAD','MOONPHASE'))]
def norm(l):return re.sub(r' bytes \d+| peak \d+','',l)
for f in ('exe','cue'):
 for mode,count in [('full',320),('moonhazard-pace',40),('moonhazardclose-pace',40)]:
  roots=[p(r,mode,f)for r in (old,new,omit)];a,b,c=map(cap,roots);assert a.keys()==b.keys()==c.keys() and len(a)==count,(mode,len(a),len(b),len(c))
  ls=list(map(lines,roots));assert [norm(x)for x in ls[0]]==[norm(x)for x in ls[1]]==[norm(x)for x in ls[2]],mode
  if mode=='full':assert sum(l.startswith('PASS')for l in ls[0])==240
  if mode!='full':
   timings=lambda root:[tuple(map(int,m)) for m in re.findall(r'HAZARDPACE \w+ updates (\d+) VBlanks (\d+)',(root/'trace.log').read_text())]
   bt,at=timings(roots[0]),timings(roots[1]);assert len(bt)==len(at)==3 and all(y[0]==x[0] and y[1]<=x[1] for x,y in zip(bt,at))
   print(f,mode,'retail VBlank timing',bt,'->',at)
   packets=[l for l in ls[1]if l.startswith('HAZARD ')];assert len(packets)==294 and all(l.endswith('drop 0')for l in packets)
   assert len([l for l in packets if l.startswith('HAZARD sweep-safe') and ' hp 4 ' in l and ' end 0 ' in l])==144
   assert len([l for l in packets if l.startswith('HAZARD orbit') and ' hp 4 ' in l])==128
   assert any('root 1630 -55 2320' in l and ' hp 0 ' in l and ' damage 5 'in l for l in packets)
   assert packets[-1].startswith('HAZARD black') and ' end 2 'in packets[-1]
   peak=max(int(re.search(r' bytes (\d+)',l)[1])for l in packets);assert peak<112*1024
   print(f,mode,'144 safe sweep +128 orbit +20 contact +2 ending state records exact; peak',peak)
  n=px=0
  for name in sorted(a):
   u,v,z=[pic(t[name])for t in (a,b,c)];d=np.any(u!=v,2);m=np.any(u!=z,2)|np.any(v!=z,2)
   assert not (d&~m).any(),name
   n+=int(d.any());px+=int(d.sum())
  print(f,mode,'PASS exact normalized trace;',count,'native views;',n,'changed;',px,'pixels within actual chamber floor omission footprint')
for m in ('full','moonhazard-pace','moonhazardclose-pace'):
 a,b=[cap(p(new,m,f))for f in ('exe','cue')];assert a.keys()==b.keys() and all(a[n].read_bytes()==b[n].read_bytes()for n in a);print(m,'EXE/CUE exact',len(a))

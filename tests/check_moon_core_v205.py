#!/usr/bin/env python3
"""Verify the independently textured orange core; sweep/contact remain unchanged."""
from pathlib import Path
import re,sys,hashlib
import numpy as np
from PIL import Image
old,new,omit,diag=map(Path,sys.argv[1:5])
def files(p):return {f.name:hashlib.sha256(f.read_bytes()).digest()for f in (p/'src').iterdir()if f.is_file()}
a,b,c=map(files,(old,new,omit))
assert a.keys()==b.keys()==c.keys() and {n for n in a if a[n]!=b[n]}=={'moon_scene.h','moon_relief_texture.h'}
def strip(p):
 s=(p/'src/moon_scene.h').read_text()
 if p==new:
  i=s.index('/* C1630/C1631:');j=s.index('static void moon_hazard_draw(void)',i);s=s[:i]+s[j:]
 i=s.index(' int a=g_trace.frames*53;',s.index('static void moon_hazard_draw(void)'));j=s.index(' int t=moon_sweep_tick,zs=',i)
 return s[:i]+s[j:]
assert strip(old)==strip(new)==(omit/'src/moon_scene.h').read_text()
def words(p):return np.array([int(x,16) for x in re.findall(r'0x[0-9a-fA-F]{4}',(p/'src/moon_relief_texture.h').read_text())],dtype=np.uint16).reshape(64,64)
a,b=words(old),words(new)
assert np.all(a[:32]==b[:32]) and np.all(a[32:,32:]==b[32:,32:]) and not a[32:,:32].any() and np.all(b[32:,:32])
print('PASS only the core draw and 1024 unused RGB555 atlas words change; other 3072 words, sweep, physics and hit/ending code exactly preserved')
def p(root,m,f):return root/'build'/f'{m}-{f}'
def cap(d):return {f.name:f for f in (d/'build').glob('*.ppm')}
def pic(x):return np.array(Image.open(x).convert('RGB'))
def lines(d):return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith(('PASS','BIRD','bird ','FLY','HAZARD','MOONLOAD','MOONPHASE'))]
def norm(l):return re.sub(r' bytes \d+| peak \d+','',l)
for f in ('exe','cue'):
 for mode,count in [('full',320),('moonhazard',40),('moonhazardclose',40)]:
  roots=[p(r,mode,f)for r in (old,new,omit)];a,b,c=map(cap,roots);assert a.keys()==b.keys()==c.keys() and len(a)==count,(mode,len(a),len(b),len(c))
  ls=list(map(lines,roots));assert [norm(x)for x in ls[0]]==[norm(x)for x in ls[1]]==[norm(x)for x in ls[2]],mode
  if mode=='full':assert sum(l.startswith('PASS')for l in ls[0])==240
  if mode!='full':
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
  print(f,mode,'PASS exact normalized trace;',count,'native views;',n,'changed;',px,'pixels within actual core omission footprint')
 d=p(diag,'moonload-vram',f)
 rv=re.findall(r'PINKVRAM \S+ count (\d+) hash (\w+) bad (\d+) adjacent (\d+)',(d/'trace.log').read_text());assert len(rv)==3 and len(set(t[1]for t in rv))==1 and all(t[0]==str(i) and t[2:]==('0','0')for i,t in enumerate(rv,1))
 print(f,'PASS actual atlas and 8192 neighboring VRAM words exact on all 3 reads',rv[0][1])
for m in ('full','moonhazard','moonhazardclose'):
 a,b=[cap(p(new,m,f))for f in ('exe','cue')];assert a.keys()==b.keys() and all(a[n].read_bytes()==b[n].read_bytes()for n in a);print(m,'EXE/CUE exact',len(a))

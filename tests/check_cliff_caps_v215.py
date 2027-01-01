#!/usr/bin/env python3
"""Verify independently authored red and fuchsia cap materials on the existing mesh."""
from pathlib import Path
import re,sys,hashlib
import numpy as np
from PIL import Image
old,new,mark,diag=map(Path,sys.argv[1:5])
def files(p):
    return {f.name:hashlib.sha256(f.read_bytes()).digest() for f in (p/'src').iterdir()if f.is_file()}
a,b=map(files,(old,new));assert a.keys()==b.keys()
assert {n for n in a if a[n]!=b[n]}=={'day_textures.h'}
def strip(p):
 s=(p/'src/day_textures.h').read_text();tiles=[]
 for n in ('day_cliff_red_tex','day_cliff_pulse_tex'):
  i=s.index(n);a=s.index('{',i)+1;b=s.index('};',a);w=[int(x,16) for x in re.findall(r'0x[0-9a-fA-F]+',s[a:b])];assert len(w)==4096
  tiles.append(w);s=s[:a]+s[b:]
 return s,tiles
u,wa=strip(old);v,wb=strip(new);assert u==v
print('PASS only the two existing cap texture arrays change; changed RGB555 words',*[sum(x!=y for x,y in zip(u,v)) for u,v in zip(wa,wb)])
def path(root,mode,f):
 options=[root/'build'/f'{mode}-{f}']
 if mode=='full':options.extend([root/'build'/f'full-clearance-{f}',root/'build'/f'full-v215-{f}'])
 if mode=="cliffpalette":options.insert(0,root/"build"/f"cliffpalette2-{f}")
 if mode=='cliffload':options.append(root/'build'/f'cliffload-v215-{f}')
 for p in options:
  if (p/'trace.log').exists():return p
 raise FileNotFoundError(options)
def cap(p,mode):
 return {f.name:f for f in (p/'build').glob('caporbit-*.ppm' if mode=='cliffpalette' else '*.ppm')}
def lines(p):return [l for l in(p/'trace.log').read_text().splitlines()if l.startswith(('PASS','BIRD','bird ','FLY','CAPORBIT ','CAPORBITPACE'))]
def pic(p):return np.array(Image.open(p).convert('RGB'))
for f in ('exe','cue'):
 for mode,count in [('full',320),('cliffpalette',96)]:
  ar,br,mr=[path(r,mode,f if r!=mark else 'exe') for r in (old,new,mark)]
  a,b,m=[cap(p,mode) for p in(ar,br,mr)];assert a.keys()==b.keys()==m.keys() and len(a)==count
  x,y=map(lines,(ar,br));assert x==y,(mode,f)
  if mode=='full':assert sum(l.startswith('PASS')for l in y)==240
  if mode=='cliffpalette':
   packets=[l for l in y if l.startswith('CAPORBIT ')]
   assert len(packets)==1024 and all(l.endswith('drop 0')for l in packets)
   assert any('PASS CLIFFPALETTE' in l for l in y)
   print(f,'8 actual normal/close orbits, VBlank and packet trace exact')
  n=px=0
  for k in a:
   u,v,z=[pic(t[k])for t in (a,b,m)];d=np.any(u!=v,2);rb=np.minimum(z[:,:,0],z[:,:,2]);mask=(rb>z[:,:,1])&(rb>0)
   assert not (d&~mask).any(),(mode,k,(d&~mask).sum())
   n+=int(d.any());px+=int(d.sum())
  print(f,mode,'PASS exact state trace;',count,'native views;',n,'changed;',px,'pixels within actual cap marker')
 for r in old,new:
  z=[l for l in (path(r,'cliffload',f)/'trace.log').read_text().splitlines() if l.startswith('CLIFFLOAD')]
  if r==old:base=z
  else:assert z==base
 s=(path(diag,'cliffload',f)/'trace.log').read_text()
 assert re.findall(r'CLIFFVRAM \d+ count (\d+) hash (\w+) bad (\d+) adjacent (\d+)',s)==[(str(k),'ab90f910','0','0')for k in range(1,4)]
 print(f,'PASS actual three day scene loads, 8192 new and 20480 neighboring VRAM words exact, hash ab90f910, unchanged retail load pace')
for mode in ('full','cliffpalette'):
 a,b=[cap(path(new,mode,f),mode)for f in('exe','cue')]
 assert a.keys()==b.keys() and all(a[k].read_bytes()==b[k].read_bytes() for k in a)
 print(mode,'EXE/CUE exact',len(a))

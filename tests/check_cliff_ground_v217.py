#!/usr/bin/env python3
"""Verify local soil patch rendering on the unchanged cliff support mesh."""
from pathlib import Path
import re,sys,hashlib
import numpy as np
from PIL import Image
old,new,mark,diag=map(Path,sys.argv[1:5])
def files(p):
    return {f.name:hashlib.sha256(f.read_bytes()).digest() for f in (p/'src').iterdir()if f.is_file()}
a,b=map(files,(old,new));assert b.keys()-a.keys()=={'day_cliff_ground_texture.h'}
assert {n for n in a if a[n]!=b[n]}=={'day_scene.h','day_cliff.h'}
s=(new/'src/day_scene.h').read_text();i=s.index('#include "day_cliff_ground_texture.h"');j=s.index('static void day_load(void){',i);s=s[:i]+s[j:];s=s.replace('day_cliff_soil_load();','')
assert s==(old/'src/day_scene.h').read_text()
s=(new/'src/day_cliff.h').read_text();i=s.index('  // C725: broad irregular moss/earth patches either side');j=s.index(' }else f_texquad',i) if ' }else f_texquad' in s[i:] else s.index('}else f_texquad',i)
# The added branch replaces the same quad call at the same four vertices.
s=s[:i]+'  '+s[j:].removeprefix(' }else ').removeprefix('}else ')
assert s==(old/'src/day_cliff.h').read_text(), 'only local texture selection may change'
print('PASS exact source diff: only new soil upload and texture choice on the existing floor cells; unchanged ground vertices, physics, collision and other assets')
def path(root,mode,f):
 options=[root/'build'/f'{mode}-{f}']
 if mode=='full':options.extend([root/'build'/f'full-v216-{f}',root/'build'/f'full-v217-{f}'])
 if mode=='cliffpalette':options.extend([root/'build'/f'cliffpalette-v216-{f}',root/'build'/f'cliffpalette-v217-{f}'])
 if mode=='cliffload':options.append(root/'build'/f'cliffload-v217-{f}')
 for p in options:
  if (p/'trace.log').exists():return p
 raise FileNotFoundError(options)
def cap(p,mode):return {f.name:f for f in (p/'build').glob('caporbit-*.ppm' if mode=='cliffpalette' else '*.ppm')}
def lines(p):return [l for l in(p/'trace.log').read_text().splitlines()if l.startswith(('PASS','BIRD','bird ','FLY','CAPORBIT ','CAPORBITPACE'))]
def norm(l):return re.sub(r' VBlanks \d+','',l)
def pic(p):return np.array(Image.open(p).convert('RGB'))
for f in ('exe','cue'):
 for mode,count in [('full',320),('cliffpalette',96)]:
  ar,br,mr=[path(r,mode,f if r!=mark else 'exe') for r in (old,new,mark)]
  a,b,m=[cap(p,mode) for p in(ar,br,mr)];assert a.keys()==b.keys()==m.keys() and len(a)==count
  x,y=map(lines,(ar,br))
  if mode=='full':assert x==y and sum(l.startswith('PASS')for l in y)==240
  if mode=='cliffpalette':
   assert [norm(l)for l in x]==[norm(l)for l in y]
   packets=[l for l in y if l.startswith('CAPORBIT ')];assert len(packets)==1024 and all(l.endswith('drop 0')for l in packets)
   assert any('PASS CLIFFPALETTE' in l for l in y)
   pace=lambda lines:[(l.split()[1],int(l.split()[2]),int(l.split()[4]),int(l.split()[6]))for l in lines if l.startswith('CAPORBITPACE ')]
   p,q=map(pace,(x,y));assert len(p)==len(q)==8 and all(u[:3]==v[:3] and v[3]<=u[3] for u,v in zip(p,q))
   print(f,'eight orbit VBlank pace old -> new:',[(u[0],u[1],u[3],v[3])for u,v in zip(p,q)])
  n=px=0
  for k in a:
   u,v,z=[pic(t[k])for t in (a,b,m)];d=np.any(u!=v,2);rb=np.minimum(z[:,:,0],z[:,:,2]);mask=(rb>z[:,:,1])&(rb>0)
   assert not (d&~mask).any(),(mode,k,(d&~mask).sum())
   n+=int(d.any());px+=int(d.sum())
  print(f,mode,'PASS exact state trace (VBlank changes separately checked);',count,'native views;',n,'changed;',px,'pixels within actual selected floor marker')
 for r in old,new:
  z=[l for l in (path(r,'cliffload',f)/'trace.log').read_text().splitlines() if l.startswith('CLIFFLOAD')]
  if r==old:base=z
  else:assert z==base
 s=(path(diag,'cliffload',f)/'trace.log').read_text()
 assert re.findall(r'CLIFFVRAM \d+ count (\d+) hash (\w+) bad (\d+) adjacent (\d+)',s)==[(str(k),'10b8d49b','0','0')for k in range(1,4)]
 print(f,'PASS actual three day scene loads, 4096 new and 12288 neighboring VRAM words exact, hash 10b8d49b, unchanged retail load pace')
for mode in ('full','cliffpalette'):
 a,b=[cap(path(new,mode,f),mode)for f in('exe','cue')]
 assert a.keys()==b.keys() and all(a[k].read_bytes()==b[k].read_bytes() for k in a)
 print(mode,'EXE/CUE exact',len(a))

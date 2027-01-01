#!/usr/bin/env python3
"""Verify local leaf fringe and cool lower-wall lighting on existing surfaces."""
from pathlib import Path
import re,sys,hashlib
import numpy as np
from PIL import Image
old,new,mark=map(Path,sys.argv[1:4])
def files(p):
    return {f.name:hashlib.sha256(f.read_bytes()).digest() for f in (p/'src').iterdir()if f.is_file()}
a,b=map(files,(old,new));assert a.keys()==b.keys()
assert {n for n in a if a[n]!=b[n]}=={'day_cliff.h'}
s=(new/'src/day_cliff.h').read_text()
i=s.index('/* C725: cool blue light');j=s.index('static void day_cliff_decor(void){',i);s=s[:i]+s[j:]
i=s.index('  if(z<5320)day_lit_quad(');j=s.index('  else f_texquad',i);s=s[:i]+'  '+s[j:].removeprefix('  else ')
i=s.index(' /* C725: serrated low leaf clusters');j=s.index('\n}\nstatic void day_cliff_cap',i);s=s[:i]+s[j+1:]
# Trailing newline before the function closure is retained.
assert s==(old/'src/day_cliff.h').read_text()
print('PASS exact source diff: only decorative low leaf groups and cool light on the existing high wall; all collision/support/other assets unchanged')
def path(root,mode,f):
 options=[root/'build'/f'{mode}-{f}']
 if mode=='full':options.extend([root/'build'/f'full-v217-{f}',root/'build'/f'full-v219-{f}',root/'build'/f'full-combined-{f}'])
 if mode=='cliffpalette':options.extend([root/'build'/f'cliffpalette-v217-{f}',root/'build'/f'cliffpalette-combined-{f}'])
 for p in options:
  if (p/'trace.log').exists():return p
 raise FileNotFoundError(options)
def cap(p,mode):return {f.name:f for f in (p/'build').glob('caporbit-*.ppm' if mode=='cliffpalette' else '*.ppm')}
def lines(p):return [l for l in(p/'trace.log').read_text().splitlines()if l.startswith(('PASS','BIRD','bird ','FLY','CAPORBIT ','CAPORBITPACE'))]
def norm(l):return re.sub(r' bytes \d+| peak \d+| VBlanks \d+','',l)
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
   p,q=map(pace,(x,y));assert len(p)==len(q)==8 and all(u[:2]==v[:2] and v[2]<112*1024 for u,v in zip(p,q))
   print(f,'eight orbit VBlank pace old -> new:',[(u[0],u[1],u[3],v[3])for u,v in zip(p,q)])
  n=px=0
  for k in a:
   u,v,z=[pic(t[k])for t in (a,b,m)];d=np.any(u!=v,2);rb=np.minimum(z[:,:,0],z[:,:,2]);mask=(rb>z[:,:,1])&(rb>0)
   assert not (d&~mask).any(),(mode,k,(d&~mask).sum())
   n+=int(d.any());px+=int(d.sum())
  print(f,mode,'PASS exact state trace (render-only counters normalized on direct orbits);',count,'native views;',n,'changed;',px,'pixels within actual shrub/wall marker')
for mode in ('full','cliffpalette'):
 a,b=[cap(path(new,mode,f),mode)for f in('exe','cue')]
 assert a.keys()==b.keys() and all(a[k].read_bytes()==b[k].read_bytes() for k in a)
 print(mode,'EXE/CUE exact',len(a))

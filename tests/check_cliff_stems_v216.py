#!/usr/bin/env python3
"""Verify the independently reconstructed shallow underside and narrow stem."""
from pathlib import Path
import re,sys,hashlib
import numpy as np
from PIL import Image
old,new,markold,marknew=map(Path,sys.argv[1:5])
def files(p):
    return {f.name:hashlib.sha256(f.read_bytes()).digest() for f in (p/'src').iterdir()if f.is_file()}
a,b=map(files,(old,new));assert a.keys()==b.keys()
assert {n for n in a if a[n]!=b[n]}=={'day_cliff.h'}
def strip(p):
 s=(p/'src/day_cliff.h').read_text();i=s.index('static void day_cliff_cap');j=s.index('static void day_cliff_shadow',i)
 x=s[i:j];u=x.index('uint16_t old=tpage;')
 v=x.index('  ttri(ring[1][i],ring[1][j],ring[0][j]');e=x.index(';',v)+1
 upper=x[:e].replace('root={c->x,c->y+125,c->z}','root={c->x,c->y+38,c->z}')
 return s[:i]+upper+s[j:]
assert strip(old)==strip(new)
assert 'i<3;i++' in (new/'src/day_cliff.h').read_text()
print('PASS only the lower cap draw helper changes; exact upper mesh/UV, terrain, collision, all textures and other sources preserved')
def path(root,mode,f):
 options=[root/'build'/f'{mode}-{f}']
 if mode=='full':options.extend([root/'build'/f'full-v215-{f}',root/'build'/f'full-v216-{f}'])
 if mode=='cliffpalette':options=[root/'build'/f'cliffpalette2-{f}',root/'build'/f'cliffpalette-v216-{f}']+options
 for p in options:
  if (p/'trace.log').exists():return p
 raise FileNotFoundError(options)
def cap(p,mode):
 return {f.name:f for f in (p/'build').glob('caporbit-*.ppm' if mode=='cliffpalette' else '*.ppm')}
def lines(p):return [l for l in(p/'trace.log').read_text().splitlines()if l.startswith(('PASS','BIRD','bird ','FLY','CAPORBIT ','CAPORBITPACE'))]
def norm(l):return re.sub(r' bytes \d+| peak \d+| VBlanks \d+','',l)
def pic(p):return np.array(Image.open(p).convert('RGB'))
for f in ('exe','cue'):
 for mode,count in [('full',320),('cliffpalette',96)]:
  ar,br,m0,m1=[path(r,mode,f if r in(old,new) else 'exe') for r in (old,new,markold,marknew)]
  a,b,c,d=[cap(p,mode) for p in(ar,br,m0,m1)];assert a.keys()==b.keys()==c.keys()==d.keys() and len(a)==count
  x,y=map(lines,(ar,br))
  if mode=='full':assert x==y and sum(l.startswith('PASS')for l in y)==240
  else:
   assert [norm(l)for l in x]==[norm(l)for l in y]
   packets=[l for l in y if l.startswith('CAPORBIT ')];assert len(packets)==1024 and all(l.endswith('drop 0')for l in packets)
   assert any('PASS CLIFFPALETTE' in l for l in y)
   pace=lambda lines:[(l.split()[1],int(l.split()[2]),int(l.split()[4]),int(l.split()[6]))for l in lines if l.startswith('CAPORBITPACE ')]
   p,q=map(pace,(x,y));assert len(p)==len(q)==8 and all(u[:2]==v[:2] and v[2]<112*1024 and v[3]<=u[3]+6 for u,v in zip(p,q))
   print(f,'eight orbit VBlank pace old -> new:',[(u[0],u[1],u[3],v[3])for u,v in zip(p,q)])
  n=px=0
  for k in a:
   u,v,z,w=[pic(t[k])for t in (a,b,c,d)];diff=np.any(u!=v,2)
   rb=np.minimum(z[:,:,0],z[:,:,2]);mask0=(rb>z[:,:,1])&(rb>0);rb=np.minimum(w[:,:,0],w[:,:,2]);mask1=(rb>w[:,:,1])&(rb>0)
   assert not (diff&~(mask0|mask1)).any(),(mode,k,(diff&~(mask0|mask1)).sum())
   n+=int(diff.any());px+=int(diff.sum())
  print(f,mode,'PASS exact state trace (render-only counters normalized on direct orbits);',count,'native views;',n,'changed;',px,'pixels inside old/new underside marker support')
for mode in ('full','cliffpalette'):
 a,b=[cap(path(new,mode,f),mode)for f in('exe','cue')]
 assert a.keys()==b.keys() and all(a[k].read_bytes()==b[k].read_bytes() for k in a)
 print(mode,'EXE/CUE exact',len(a))

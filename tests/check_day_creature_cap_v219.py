#!/usr/bin/env python3
"""Actual native cap rendering, real input state retention and local support."""
from pathlib import Path
import sys,re,hashlib
import numpy as np
from PIL import Image,ImageDraw
old,new,om,nm=map(Path,sys.argv[1:5])
def files(p):return {f.name:hashlib.sha256(f.read_bytes()).digest() for f in (p/'src').iterdir()if f.is_file()}
a,b=map(files,(old,new));assert b.keys()-a.keys()=={'day_creature_cap_texture.h'} and not a.keys()-b.keys()
assert {n for n in a if a[n]!=b[n]}=={'day_scene.h'}
s=(new/'src/day_scene.h').read_text()
s=s.replace('#include "day_creature_cap_texture.h"\n','')
s=s.replace(' RECT c={640,136,32,32};LoadImage(&c,(const uint32_t*)day_creature_cap_tex);DrawSync(0);\n','')
i=s.index('/* Local cap artwork,');j=s.index('static __attribute__((noinline)) void day_creature_near(void)',i);s=s[:i]+s[j:]
s=s.replace('capy-13+alert*3/128','capy-21+alert*5/128').replace('y+capy-15+alert*3/128','y+capy-25+alert*6/128')
s=s.replace('  day_creature_cap_face(top,capcrown[i],capcrown[k],x,z);\n  day_creature_cap_face(capcrown[i],capcrown[k],caprim[i],x,z);\n  day_creature_cap_face(capcrown[k],caprim[k],caprim[i],x,z);','  tri(top,capcrown[i],capcrown[k],i==2?0xa449b7:(i&1)?0x501473:0x77268f);\n  quad(capcrown[i],capcrown[k],caprim[i],caprim[k],(i&1)?0x54146f:0x7d279c);')
assert s==(old/'src/day_scene.h').read_text()
print('PASS exact source diff: independent cap material and modest crown height only; all attack, collision, body and green response code unchanged')
def p(root,mode,f):
 if root==old and mode=='full' and (root/'build'/f'full-v219-{f}').exists():return root/'build'/f'full-v219-{f}'
 return root/'build'/f'creature-cap-{mode}-{f}'
def cap(p):return {f.name:f for f in (p/'build').glob('*.ppm')}
def lines(p,mode):
 ls=(p/'trace.log').read_text().splitlines()
 if mode=='full':return [l for l in ls if l.startswith(('PASS','BIRD','bird ','FLY'))]
 return [re.sub(r'packetbytes \d+','packetbytes RENDER',l) for l in ls if l.startswith(('CREATURE','PASS'))]
def pic(p):return np.array(Image.open(p).convert('RGB'))
def mask(z):
 a=z.astype('int16');return (a[:,:,0]>200)&(a[:,:,2]>200)&(a[:,:,1]<80)
for f in ('exe','cue'):
 for mode,count in [('full',320),('direct',42),('orbit',19)]:
  ar,br,m1,m2=[p(r,mode,f if r in (old,new) else 'exe') for r in (old,new,om,nm)]
  x,y=map(lambda t:lines(t,mode),(ar,br));assert x==y,(mode,f)
  if mode=='full':assert sum(l.startswith('PASS')for l in y)==240
  a,b,c,d=map(cap,(ar,br,m1,m2))
  assert a.keys()==b.keys()==c.keys()==d.keys() and len(a)==count,(mode,len(a),len(b),len(c),len(d))
  n=px=0
  for k in a:
   u,v,z,w=[pic(t[k])for t in (a,b,c,d)]
   diff=np.any(u!=v,2);support=mask(z)|mask(w)
   assert not (diff&~support).any(),(mode,k,(diff&~support).sum())
   n+=int(diff.any());px+=int(diff.sum())
  print(f,mode,'PASS exact state records (local render packet size normalized);',count,'views;',n,'changed;',px,'pixels only within union of actual old/new cap markers')
for mode in ('full','direct','orbit'):
 a,b=[cap(p(new,mode,f))for f in ('exe','cue')]
 assert a.keys()==b.keys() and all(a[k].read_bytes()==b[k].read_bytes() for k in a)
 print(mode,'EXE/CUE exact',len(a))

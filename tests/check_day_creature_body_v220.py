#!/usr/bin/env python3
"""Actual native creature body silhouette and articulated paddle scope."""
from pathlib import Path
import sys,re,hashlib
import numpy as np
from PIL import Image
old,new,om,nm=map(Path,sys.argv[1:5])
def files(p):return {f.name:hashlib.sha256(f.read_bytes()).digest() for f in (p/'src').iterdir()if f.is_file()}
a,b=map(files,(old,new));assert a.keys()==b.keys()
assert {n for n in a if a[n]!=b[n]}=={'day_scene.h'}
def split(p):
 s=(p/'src/day_scene.h').read_text()
 i=s.index('static __attribute__((noinline)) void day_creature_near(void)')
 j=s.index('/* Preserve the legacy distant path',i)
 return s[:i],s[i:j],s[j:]
u,v=map(split,(old,new));assert u[0]==v[0] and u[2]==v[2]
# Binding and all cap surfaces retained; the response and controller code
# outside the near renderer are byte-identical.
for token in ['if(day_enemy&&!day_enemy_timer)return;', 'if(day_enemy&&age>=5){day_green_response(age);return;}', 'int h=34+alert*64/128,capy=-h;', 'capcrown[i]=day_creature_p(x,y,z,ang,30,capy-13+alert*3/128);','caprim[i]=day_creature_p(x,y,z,ang,56,capy-6);','capunder[i]=day_creature_p(x,y,z,ang,43,capy+4);','Pos top={x,y+capy-15+alert*3/128,z},under={x,y+capy+8,z};','day_creature_cap_face(top,capcrown[i],capcrown[k],x,z);','day_creature_cap_face(capcrown[i],capcrown[k],caprim[i],x,z);','day_creature_cap_face(capcrown[k],caprim[k],caprim[i],x,z);','quad(caprim[i],caprim[k],capunder[i],capunder[k],(i&1)?0x361353:0x4c1b67);','tri(under,capunder[k],capunder[i],0x43195d);','if(day_enemy)day_contact_flash(x,y,z,age);']:
 assert token in u[1] and token in v[1],token
print('PASS exact source diff restricted to near creature body, face placement, shading and bent paddles; cap, response, attacks, collisions and all other assets unchanged')
def p(root,mode,f):
 if root==old and mode!='close' and (root/'build'/f'creature-cap-{mode}-{f}').exists():return root/'build'/f'creature-cap-{mode}-{f}'
 return root/'build'/f'creature-body-{mode}-{f}'
def cap(p):return {f.name:f for f in (p/'build').glob('*.ppm')}
def lines(p,mode):
 ls=(p/'trace.log').read_text().splitlines()
 if mode=='full':return [l for l in ls if l.startswith(('PASS','BIRD','bird ','FLY'))]
 return [re.sub(r'packetbytes \d+','packetbytes RENDER',l) for l in ls if l.startswith(('CREATURE','PASS'))]
def pic(p):return np.array(Image.open(p).convert('RGB'))
def mask(z):
 a=z.astype('int16');return (a[:,:,0]>200)&(a[:,:,2]>200)&(a[:,:,1]<80)
for f in ('exe','cue'):
 for mode,count in [('full',320),('direct',42),('orbit',19),('close',19)]:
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
  print(f,mode,'PASS exact state records (local render packet size normalized);',count,'views;',n,'changed;',px,'pixels only within union of actual old/new creature body/paddle markers')
for mode in ('full','direct','orbit','close'):
 a,b=[cap(p(new,mode,f))for f in ('exe','cue')]
 assert a.keys()==b.keys() and all(a[k].read_bytes()==b[k].read_bytes() for k in a)
 print(mode,'EXE/CUE exact',len(a))

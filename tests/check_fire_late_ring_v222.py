#!/usr/bin/env python3
"""Actual native late fire-ring footprint and ordering-table scope."""
from pathlib import Path
import sys,re,hashlib
import numpy as np
from PIL import Image
old,new,om,nm=map(Path,sys.argv[1:5])
def files(p):return {f.name:hashlib.sha256(f.read_bytes()).digest() for f in (p/'src').iterdir()if f.is_file()}
a,b=map(files,(old,new));assert a.keys()==b.keys()
assert {n for n in a if a[n]!=b[n]}=={'fire_scene.h'}
s=(new/'src/fire_scene.h').read_text();i=s.index('/* C1230/1255:');j=s.index('static void fire_leaf_draw',i);s=s[:i]+s[j:];s=s.replace('fire_late_ring_floor();','fire_ring_draw(0,3550,360,285);',1);assert s==(old/'src/fire_scene.h').read_text()
assert 'ground_pass=2;tpage=fire_ring_page' in (new/'src/fire_scene.h').read_text()
print('PASS only the late visual floor ring changes, original packed atlas, exact collision, route, HUD, first ring and all other source unchanged')
def p(root,mode,f):
 if root==old and mode=='full' and (root/'build'/f'dayhair-full-{f}').exists():return root/'build'/f'dayhair-full-{f}'
 if mode=='full':return root/'build'/f'full-v222-{f}'
 return root/'build'/f'firering-v222-{f}'
def cap(p):return {f.name:f for f in (p/'build').glob('*.ppm')}
def lines(p):return (p/'trace.log').read_text().splitlines()
def pic(p):return np.array(Image.open(p).convert('RGB'))
def mask(z):return (z[:,:,0]>200)&(z[:,:,2]>200)&(z[:,:,1]<80)
for f in ('exe','cue'):
 for mode,count in [('full',320),('firering',74)]:
  ar,br,m1,m2=[p(r,mode,f if r in (old,new) else 'exe') for r in (old,new,om,nm)]
  x,y=map(lines,(ar,br))
  if mode=='full':
   xx,yy=[[l for l in t if l.startswith(('PASS','BIRD','bird ','FLY'))] for t in (x,y)]
   assert xx==yy and sum(l.startswith('PASS')for l in yy)==240
  else:
   xx,yy=[[re.sub(r' polys \d+',' polys RENDER',l) for l in t if l.startswith(('PASS','FIRECORRIDOR '))] for t in (x,y)]
   assert xx==yy,(mode,f,'route')
   oldpack,newpack=[[l for l in t if l.startswith('FIREPACKET ')]for t in (x,y)]
   assert len(oldpack)==len(newpack)==768
   assert [re.sub(r' bytes \d+',' bytes RENDER',l) for l in oldpack]==[re.sub(r' bytes \d+',' bytes RENDER',l) for l in newpack]
   assert all(l.endswith('drop 0')for l in newpack)
   ox,ny=[[l for l in t if l.startswith('FIREBENCH ')] for t in (x,y)]
   assert len(ox)==len(ny)==3 and ox[:2]==ny[:2] and all('600 VBlanks updates 100' in l and l.endswith('overflow 0')for l in ny)
   print(f,'all three 100/600 benchmarks retained; late max polygon change',ox[-1],ny[-1])
   print(f,'768 actual normal/close orbit states exact (render packet sizes normalized), zero drops, peak',max(int(l.split()[7]) for l in newpack))
  a,b,c,d=map(cap,(ar,br,m1,m2))
  assert a.keys()==b.keys()==c.keys()==d.keys() and len(a)==count,(mode,len(a),len(b),len(c),len(d))
  n=px=0
  for k in a:
   u,v,z,w=[pic(t[k])for t in (a,b,c,d)]
   diff=np.any(u!=v,2);support=mask(z)|mask(w)
   assert not (diff&~support).any(),(mode,k,(diff&~support).sum())
   if mode=='full' and not k.startswith('fire-'):assert not diff.any(),k
   n+=int(diff.any());px+=int(diff.sum())
  print(f,mode,'PASS exact state records;',count,'views;',n,'changed;',px,'pixels only within union of true late wood-ring marker support')
for mode in ('full','firering'):
 a,b=[cap(p(new,mode,f))for f in ('exe','cue')]
 assert a.keys()==b.keys() and all(a[k].read_bytes()==b[k].read_bytes() for k in a)
 print(mode,'EXE/CUE exact',len(a))

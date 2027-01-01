#!/usr/bin/env python3
"""Native local hair texture scope and retained actual state records."""
from pathlib import Path
import sys,hashlib
import numpy as np
from PIL import Image
old,new,mark=map(Path,sys.argv[1:4])
def files(p):return {f.name:hashlib.sha256(f.read_bytes()).digest() for f in (p/'src').iterdir()if f.is_file()}
a,b=map(files,(old,new));assert a.keys()==b.keys()
assert {n for n in a if a[n]!=b[n]}=={'day_scene.h','day_alice_model.h','day_alice_hair_texture.h'}
s=(new/'src/day_alice_hair_texture.h').read_text();i=s.index('\nstatic const uint16_t day_alice_hair_half');assert s[:i]==(old/'src/day_alice_hair_texture.h').read_text()
s=(new/'src/day_alice_model.h').read_text();i=s.index('/* Independent early daylight palette changes');j=s.index('static void day_alice_load(void)',i);s=s[:i]+s[j:];s=s.replace(' day_hair_material_level=0;\n','');assert s==(old/'src/day_alice_model.h').read_text()
s=(new/'src/day_scene.h').read_text().replace(' day_early_hair_update(!day_invited);\n','');assert s==(old/'src/day_scene.h').read_text()
print('PASS exact source diff only independent local hair material levels and upload state; original atlas, geometry, animation, collision and other assets unchanged')
def p(root,mode,f):
 if root==old and mode=='full' and (root/'build'/f'creature-body-full-{f}').exists():return root/'build'/f'creature-body-full-{f}'
 return root/'build'/f'dayhair-{mode}-{f}'
def cap(p):return {f.name:f for f in (p/'build').glob('*.ppm')}
def lines(p,mode):
 ls=(p/'trace.log').read_text().splitlines()
 return [l for l in ls if l.startswith(('PASS','BIRD','bird ','FLY','HAIR'))]
def pic(p):return np.array(Image.open(p).convert('RGB'))
def mask(z):return (z[:,:,0]>200)&(z[:,:,2]>200)&(z[:,:,1]<80)
for f in ('exe','cue'):
 for mode,count in [('full',320),('short',38),('boundary',5)]:
  ar,br,mr=[p(r,mode,f if r!=mark else 'exe') for r in (old,new,mark)]
  x,y=map(lambda t:lines(t,mode),(ar,br));assert x==y,(mode,f)
  if mode=='full':assert sum(l.startswith('PASS')for l in y)==240
  a,b,c=map(cap,(ar,br,mr));assert a.keys()==b.keys()==c.keys() and len(a)==count,(mode,len(a),len(b),len(c))
  n=px=0
  for k in a:
   u,v,z=[pic(t[k])for t in (a,b,c)]
   d=np.any(u!=v,2)
   assert not (d&~mask(z)).any(),(mode,k,(d&~mask(z)).sum())
   if mode=='full' and not k.startswith('day-'):assert not d.any(),k
   if mode=='boundary' and k=='hair-boundary-restore.ppm':assert not d.any(),k
   n+=int(d.any());px+=int(d.sum())
  print(f,mode,'PASS exact state records;',count,'views;',n,'changed;',px,'pixels only within actual hair texture marker')
for mode in ('full','short','boundary'):
 a,b=[cap(p(new,mode,f))for f in ('exe','cue')]
 assert a.keys()==b.keys() and all(a[k].read_bytes()==b[k].read_bytes() for k in a)
 print(mode,'EXE/CUE exact',len(a))

if len(sys.argv)>4:
 diag=Path(sys.argv[4])
 import re
 tex=(new/'src/day_alice_hair_texture.h').read_text()
 words=[int(v,16) for v in re.findall(r'0x[0-9a-f]{4}',tex)];assert len(words)==3*4096
 hashes=[]
 for off in (0,4096,8192):
  h=2166136261
  for v in words[off:off+4096]:
   h=((h^(v&255))*16777619)&0xffffffff
   h=((h^(v>>8))*16777619)&0xffffffff
  hashes.append(f'{h:08x}')
 for f in ('exe','cue'):
  ls=(diag/'build'/f'dayhair-vram-{f}'/'trace.log').read_text().splitlines()
  rows=[r for r in ls if r.startswith('HAIRVRAM ')]
  assert len(rows)==5 and all(r.endswith('bad 0 adjacent 0')for r in rows)
  assert 'levels 1 2 2 hashes '+' '.join(hashes) in rows[-1],rows[-1]
  assert 'PASS HAIRVRAM actual controller path across all three material levels and return' in ls
  print(f,'PASS five actual uploads across all three levels and return; 4096 material words + 12288 adjacent face/blink/clothing words exact each; hashes',*hashes)

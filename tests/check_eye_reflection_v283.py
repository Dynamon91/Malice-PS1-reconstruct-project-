#!/usr/bin/env python3
"""Verify local atlas edits, real eye marker union, closed phases,
native state, VRAM and stress regression. The source references motivate
the second reflection, not an exact recovered texture or global score."""
from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,r,mo,mn,dr,trial=map(Path,sys.argv[1:7])
def arr(s):return np.array(Image.open(s).convert('RGB'))
def mask(a,b):return (a!=b).any(2)
def records(p):
 return [l for l in p.read_text().splitlines() if l.startswith(('PASS ','LID ','FLY ','FRONTPHASE','BIRD '))]
def atlas(root,name,file='day_alice_textures.h'):
 s=(root/'src'/file).read_text();i=s.index(name);j=s.index('};',i)
 return np.array([int(v,16) for v in re.findall(r'0x[0-9a-f]{4}',s[i:j])])
a={p.name:p.read_bytes() for p in (b/'src').iterdir()if p.is_file()};z={p.name:p.read_bytes() for p in (r/'src').iterdir()if p.is_file()}
assert a.keys()==z.keys() and {k for k in a if a[k]!=z[k]}=={'day_alice_textures.h','day_alice_half_lid_texture.h'}
for name in ['day_alice_blink','day_bat_wood','day_bat_metal']:
 assert np.array_equal(atlas(b,name),atlas(r,name))
bo=atlas(b,'day_alice_face');op=atlas(r,'day_alice_face');bp=atlas(b,'day_alice_half_lid','day_alice_half_lid_texture.h');pa=atlas(r,'day_alice_half_lid','day_alice_half_lid_texture.h')
assert pa.size==2048
d=np.flatnonzero(bo!=op);hd=np.flatnonzero(bp!=pa)
assert len(d)==103 and min(d)//64==31 and max(d)//64==43
assert len(hd)==82 and min(hd)//64+23==35 and max(hd)//64+23==43
# The first trial and selected trial modify exactly the same texel support,
# hence independently built marker textures generated from trial 1 also
# identify exact support of trial 2.
for name,file,x,y,q in [('day_alice_face','day_alice_textures.h',bo,op,d),('day_alice_half_lid','day_alice_half_lid_texture.h',bp,pa,hd)]:
 assert np.array_equal(np.flatnonzero(x!=atlas(trial,name,file)),q)
 for p in (mo,mn):
  u=atlas(p,name,file);assert np.array_equal(np.flatnonzero(u!=x),q) and np.all(u[q]==0x7c1f)
h=2166136261
for v in pa:
 for byt in (int(v)&255,int(v)>>8):h=((h^byt)*16777619)&0xffffffff
print(f'PASS closed and bat words exact; 103 open and 82 intermediate local RGB555 words modified; marker support both trials exact; strip FNV-1a {h:08x}')
for mode in ['full','phase']:
 oldname='full-v282' if mode=='full' else 'eye-v283-phase';newname='eye-v283-'+mode
 paths=[b/'build'/f'{oldname}-exe',r/'build'/f'{newname}-exe',mo/'build'/f'eye-v283-{mode}-exe',mn/'build'/f'eye-v283-{mode}-exe']
 assert all(records(p/'trace.log')==records(paths[0]/'trace.log') for p in paths[1:])
 print('PASS',mode,len(records(paths[0]/'trace.log')),'actual native records equal')
 views=sorted((paths[0]/'build').glob('*.ppm'));assert len(views)==(322 if mode=='full' else 224)
 changed=total=0
 reflections=[dict(poses=0,pixels=0,angles=set()) for _ in range(2)]
 for vp in views:
  a,c,o,n=[arr(p/'build'/vp.name) for p in paths]
  m=mask(a,c);support=mask(a,o)|mask(c,n)
  assert not (m&~support).any(),(vp.name,int((m&~support).sum()))
  if m.any():
   changed+=1;total+=int(m.sum())
   if mode=='phase': assert int(vp.stem.split('-')[-1]) not in (112,113,114)
  for i,p in enumerate(paths[:2]):
   cue=Path(str(p).replace('-exe','-cue'));q=cue/'build'/vp.name
   assert q.exists() and np.array_equal([a,c][i],arr(q)),str(q)
  if mode=='phase':
   u=arr(trial/'build/eye-v283-phase-exe/build'/vp.name)
   # A pale reflection in a formerly dark pupil texel, measured in actual
   # native output. This is visibility of the authored detail, not a
   # measure of exact source color or a claim that every eye is visible.
   for i,z in enumerate([u,c]):
    zz=z.astype(int);m=(a.max(2)<100)&(zz.min(2)>=180)&(zz[:,:,1]>=zz[:,:,0]-8)&(zz[:,:,1]>=zz[:,:,2]-8)
    if m.any():reflections[i]['poses']+=1;reflections[i]['pixels']+=int(m.sum());reflections[i]['angles'].add(vp.stem.split('-')[1])
 print('PASS',mode,len(views),'views / format;',changed,'changed;',total,'pixels all within actual eye marker union; EXE / CUE exact')
 if mode=='phase':
  for i,q in enumerate(reflections):print('Trial',i+1,'pale lower reflection in',q['poses'],'poses,',q['pixels'],'pixels,',len(q['angles']),'angles')
  assert reflections[1]['poses']>reflections[0]['poses'] and reflections[1]['pixels']>reflections[0]['pixels']
 for p in paths[:2]:assert records(p/'trace.log')==records(Path(str(p).replace('-exe','-cue'))/'trace.log')
for fmt in ('exe','cue'):
 p=dr/'build'/f'eye-v283-vram-{fmt}'/'trace.log';l=[x for x in p.read_text().splitlines() if x.startswith('LIDVRAM ')]
 assert l==[f'LIDVRAM loads 1 bad-strip 0 bad-upper 0 bad-lower 0 hash {h:08x} bad-face 0 bad-blink 0 later 1'],l
 print(f'PASS {fmt}: two actual 2048-word strip readbacks, both neighboring rectangles 6144 words exact, 4096 open and 4096 closed words exact per readback')
for fmt in ('exe','cue'):
 p=b/'build'/f'endurance-v282-{fmt}'/'trace.log';q=r/'build'/f'eye-v283-endurance-{fmt}'/'trace.log';st=lambda f:[l for l in f.read_text().splitlines() if l.startswith(('STRESS ','PASS STRESS '))]
 a,z=st(p),st(q);assert len(a)==len(z)==30 and a==z
 print(fmt,'PASS actual endurance state exact; last record:',z[-1])

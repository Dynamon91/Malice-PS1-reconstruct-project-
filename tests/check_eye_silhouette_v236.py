from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,r,mo,mn,dr,qa=map(Path,sys.argv[1:7])
def arr(s):return np.array(Image.open(s).convert('RGB'))
def mask(a,b):return (a!=b).any(2)
def records(p):
 return [l for l in p.read_text().splitlines() if l.startswith(('PASS ','LID ','FLY ','FRONTPHASE','BIRD '))]
def atlas(root,name,file='day_alice_textures.h'):
 s=(root/'src'/file).read_text();i=s.index(name);j=s.index('};',i)
 return np.array([int(v,16) for v in re.findall(r'0x[0-9a-f]{4}',s[i:j])])
a={p.name:p.read_bytes() for p in (b/"src").iterdir()if p.is_file()};z={p.name:p.read_bytes() for p in (r/"src").iterdir()if p.is_file()};assert a.keys()==z.keys() and {k for k in a if a[k]!=z[k]}=={"day_alice_textures.h","day_alice_half_lid_texture.h"}
for name in ['day_alice_blink','day_bat_wood','day_bat_metal']:
 assert np.array_equal(atlas(b,name),atlas(r,name))
bo=atlas(b,'day_alice_face');op=atlas(r,'day_alice_face');bp=atlas(b,'day_alice_half_lid','day_alice_half_lid_texture.h');pa=atlas(r,'day_alice_half_lid','day_alice_half_lid_texture.h')
assert pa.size==2048
d=np.flatnonzero(bo!=op);hd=np.flatnonzero(bp!=pa)
assert len(d)==356 and min(d)//64==22 and max(d)//64==43
assert len(hd)==187 and min(hd)//64+23==23 and max(hd)//64+23==43
h=2166136261
for v in pa:
 for byt in (int(v)&255,int(v)>>8):h=((h^byt)*16777619)&0xffffffff
print(f'PASS closed and bat words exact; 356 open and 187 intermediate local RGB555 words modified; strip FNV-1a {h:08x}')
for mode in ['full','phase']:
 oldname='full-v235' if mode=='full' else 'eye-v236-phase';newname='full-v236' if mode=='full' else 'eye-v236-phase'
 paths=[b/'build'/f'{oldname}-exe',r/'build'/f'{newname}-exe',mo/'build'/f'eye-v236-{mode}-exe',mn/'build'/f'eye-v236-{mode}-exe']
 assert all(records(p/'trace.log')==records(paths[0]/'trace.log') for p in paths[1:])
 print('PASS',mode,len(records(paths[0]/'trace.log')),'actual native records equal')
 views=sorted((paths[0]/'build').glob('*.ppm'));assert len(views)==(320 if mode=='full' else 224)
 changed=total=0
 for vp in views:
  a,c,o,n=[arr(p/'build'/vp.name) for p in paths]
  m=mask(a,c);support=mask(a,o)|mask(c,n)
  assert not (m&~support).any(),(vp.name,int((m&~support).sum()))
  if m.any():
   changed+=1;total+=int(m.sum())
   if mode=='phase': assert int(vp.stem.split('-')[-1]) not in (112,113,114)
  for i,p in enumerate(paths[:2]):
   cue=Path(str(p).replace('-exe','-cue'))
   q=cue/'build'/vp.name;assert q.exists(),q
   assert np.array_equal([a,c][i],arr(q)),str(q)
 print('PASS',mode,len(views),'views / format;',changed,'changed;',total,'pixels all within actual eye marker union; EXE / CUE exact')
 for p in paths[:2]:assert records(p/'trace.log')==records(Path(str(p).replace('-exe','-cue'))/'trace.log')
for fmt in ('exe','cue'):
 p=dr/'build'/f'eye-v236-vram-{fmt}'/'trace.log';l=[x for x in p.read_text().splitlines() if x.startswith('LIDVRAM ')]
 assert l==[f'LIDVRAM loads 1 bad-strip 0 bad-upper 0 bad-lower 0 hash {h:08x} bad-face 0 bad-blink 0 later 1'],l
 print(f'PASS {fmt}: two actual 2048-word strip readbacks, both neighboring rectangles 6144 words exact, 4096 open and 4096 closed words exact per readback')

for fmt in ('exe','cue'):
 p=qa/'build'/f'endurance-v233-final-0x75bcd15-{fmt}'/'trace.log';q=r/'build'/f'endurance-v236-{fmt}'/'trace.log';st=lambda f:[l for l in f.read_text().splitlines() if l.startswith(('STRESS ','PASS STRESS '))];a,z=st(p),st(q);assert len(a)==len(z)==30
 no_vblank=lambda s:re.sub(r'\d+ requested VBlanks','VBlanks',s);assert list(map(no_vblank,a))==list(map(no_vblank,z))
 print(fmt,'PASS actual endurance state exact; last record:',z[-1])

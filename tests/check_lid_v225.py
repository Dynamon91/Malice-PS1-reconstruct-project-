from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,r,mo,mn,dr=map(Path,sys.argv[1:6])
def arr(s):return np.array(Image.open(s).convert('RGB'))
def mask(a,b):return (a!=b).any(2)
def records(p):
 return [l for l in p.read_text().splitlines() if l.startswith(('PASS ','LID ','FLY ','FRONTPHASE','BIRD '))]
def atlas(root,name,file='day_alice_textures.h'):
 s=(root/'src'/file).read_text();i=s.index(name);j=s.index('};',i)
 return np.array([int(v,16) for v in re.findall(r'0x[0-9a-f]{4}',s[i:j])])
for name in ['day_alice_face','day_alice_blink','day_bat_wood','day_bat_metal']:
 assert np.array_equal(atlas(b,name),atlas(r,name))
op=atlas(r,'day_alice_face');pa=atlas(r,'day_alice_half_lid','day_alice_half_lid_texture.h')
assert pa.size==2048
d=np.flatnonzero(op[23*64:55*64]!=pa);assert len(d)==331 and min(d)//64>=1 and max(d)//64<=21
h=2166136261
for v in pa:
 for byt in (int(v)&255,int(v)>>8):h=((h^byt)*16777619)&0xffffffff
print(f'PASS full open/closed and bat atlas words exact; 331 altered words in separate 2048-word lid strip; FNV-1a {h:08x}')
for mode in ['full','phase']:
 oldname='full-v224' if mode=='full' else 'lid-v225-phase';newname='full-v225' if mode=='full' else 'lid-v225-phase'
 paths=[b/'build'/f'{oldname}-exe',r/'build'/f'{newname}-exe',mo/'build'/f'lid-v225-{mode}-exe',mn/'build'/f'lid-v225-{mode}-exe']
 assert all(records(p/'trace.log')==records(paths[0]/'trace.log') for p in paths[1:])
 print('PASS',mode,len(records(paths[0]/'trace.log')),'actual native records equal')
 views=sorted((paths[0]/'build').glob('*.ppm'));assert len(views)==(320 if mode=='full' else 112)
 changed=total=0
 for vp in views:
  a,c,o,n=[arr(p/'build'/vp.name) for p in paths]
  m=mask(a,c);support=mask(a,o)|mask(c,n)
  assert not (m&~support).any(),(vp.name,int((m&~support).sum()))
  if m.any():
   changed+=1;total+=int(m.sum())
   if mode=='phase': assert int(vp.stem.split('-')[-1]) in (110,111,115)
  for i,p in enumerate(paths[:2]):
   cue=Path(str(p).replace('-exe','-cue'))
   q=cue/'build'/vp.name;assert q.exists(),q
   assert np.array_equal([a,c][i],arr(q)),str(q)
 print('PASS',mode,len(views),'views / format;',changed,'changed;',total,'pixels all within actual eye marker union; EXE / CUE exact')
 if mode=='phase':assert changed==21 and total==6387
 for p in paths[:2]:assert records(p/'trace.log')==records(Path(str(p).replace('-exe','-cue'))/'trace.log')
for fmt in ('exe','cue'):
 p=dr/'build'/f'lid-vram-{fmt}'/'trace.log';l=[x for x in p.read_text().splitlines() if x.startswith('LIDVRAM ')]
 assert l==[f'LIDVRAM loads 1 bad-strip 0 bad-upper 0 bad-lower 0 hash {h:08x} bad-face 0 bad-blink 0 later 1'],l
 print(f'PASS {fmt}: two actual 2048-word strip readbacks, both neighboring rectangles 6144 words exact, 4096 open and 4096 closed words exact per readback')

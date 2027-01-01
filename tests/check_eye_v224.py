from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,r,mo,mn=map(Path,sys.argv[1:5])
def arr(s):return np.array(Image.open(s).convert('RGB'))
def mask(a,b):return (a!=b).any(2)
def records(p):
 return [l for l in p.read_text().splitlines() if l.startswith(('PASS ','HAIR ','FLY ','FRONTPHASE','BIRD '))]
def atlas(root,name):
 s=(root/'src/day_alice_textures.h').read_text();i=s.index(name);j=s.index('};',i)
 return np.array([int(v,16) for v in re.findall(r'0x[0-9a-f]{4}',s[i:j])])
x,y=atlas(b,'day_alice_face'),atlas(r,'day_alice_face')
diff=np.flatnonzero(x!=y);assert len(diff)==705 and min(diff//64)==22 and max(diff//64)==44
assert np.array_equal(atlas(b,'day_alice_blink'),atlas(r,'day_alice_blink'))
for name in ['day_bat_wood','day_bat_metal']:
 assert np.array_equal(atlas(b,name),atlas(r,name))
print('PASS 705 actual RGB555 face words changed; rows 22–44; blink and bat materials exact')
for mode in ('full','short'):
 paths=[b/'build'/('full-v223-exe' if mode=='full' else 'eye-v224-short-exe'),r/'build'/('full-v224-exe' if mode=='full' else 'eye-v224-short-exe'),mo/'build'/f'eye-v224-{mode}-exe',mn/'build'/f'eye-v224-{mode}-exe']
 assert all(records(p/'trace.log')==records(paths[0]/'trace.log') for p in paths[1:])
 print('PASS',mode,len(records(paths[0]/'trace.log')),'actual native records equal')
 views=sorted((paths[0]/'build').glob('*.ppm'));assert len(views)==(320 if mode=='full' else 38)
 changed=total=0
 for vp in views:
  a,c,o,n=[arr(p/'build'/vp.name) for p in paths]
  m=mask(a,c);support=mask(a,o)|mask(c,n)
  assert not (m&~support).any(),(vp.name,int((m&~support).sum()))
  if m.any():changed+=1;total+=int(m.sum())
  for i,p in enumerate(paths[:2]):
   cue=Path(str(p).replace('-exe','-cue'))
   q=cue/'build'/vp.name;assert q.exists(),q
   assert np.array_equal([a,c][i],arr(q)),str(q)
 print('PASS',mode,len(views),'views / format;',changed,'changed;',total,'pixels all within actual eye marker union; EXE / CUE exact')
 for p in paths[:2]:
  assert records(p/'trace.log')==records(Path(str(p).replace('-exe','-cue'))/'trace.log')

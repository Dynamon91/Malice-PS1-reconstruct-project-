"""Fresh controller proof that blocked feline motion cannot advance gait."""
from pathlib import Path
import argparse,hashlib
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path);p.add_argument('candidate',type=Path);a=p.parse_args()
def src(r):return {f.name:hashlib.sha256(f.read_bytes()).digest()for f in(r/'src').iterdir()if f.is_file()}
b,c=map(src,(a.baseline,a.candidate))
assert b.keys()==c.keys() and {n for n in b if b[n]!=c[n]}=={'calibration.c'}
assert (a.baseline/'tests/psx_harness.c').read_bytes()==(a.candidate/'tests/psx_harness.c').read_bytes()
def log(d,tag):return [l for l in (d/'trace.log').read_text().splitlines()if l.startswith(tag)]
def pixels(x,y):
 names={f.name for f in x.glob('*.ppm')}
 assert names=={f.name for f in y.glob('*.ppm')}
 return len(names),{n:k for n in sorted(names)if(k:=int(np.any(np.array(Image.open(x/n))!=np.array(Image.open(y/n)),axis=2).sum()))}
r=a.candidate/'build'
for fmt in ('exe','cue'):
 for root in (a.baseline,a.candidate):assert sum(l.startswith('PASS')for l in(root/'build'/f'test-{fmt}.log').read_text().splitlines())==240
 d=[r/f'catgait-{mode}-{fmt}'for mode in ('before','after')]
 for i,q in enumerate(d):
  assert log(q,'CATGAIT ')==[f'CATGAIT blocked x -1419 y 0 z -173 collisions 35 gait {0 if i else 35} idle {35 if i else 0} steps {0 if i else 35} heading 3072','CATGAIT jump x -1419 y 0 z -173 apex -132 collisions 27 airborne 22','CATGAIT retreat x -1089 y 0 z -173 steps 30 heading 1024 collisions 0 gait 0']
  assert log(q,'PASS CATGAIT ')==['PASS CATGAIT grounded blocked locomotion, airborne gait and retreat']
  assert pixels(q,r/f'catgait-{"after" if i else "before"}-exe')==(6,{})
 n,m=pixels(*d)
 assert n==6 and m=={'catgait-hold-10.ppm':2050,'catgait-hold-22.ppm':2456,'catgait-hold-34.ppm':1872,'catgait-jump.ppm':571,'catgait-touch.ppm':1401}
 print(f'PASS {fmt}: 35 stationary collisions unchanged, gait and steps 35→0; orientation retained, jump apex -132/27 collisions/22 airborne samples, retreat330 with30 actual steps, release idle; 6 native views/5 changed8350 pixels')
 for mode,tag,num,nrecords in [('dayfoeloop','DAYFOELOOP ',32,256),('daylateleaves','DAYLATELEAVES ',32,256),('sandblock-after-trunk','SANDBLOCK ',5,3),('sandblock-after-rock','SANDBLOCK ',5,3)]:
  x,y=[q/'build'/f'{mode}-{fmt}'for q in(a.baseline,a.candidate)]
  assert pixels(x,y)==(num,{})
  u,v=log(x,tag),log(y,tag)
  assert len(u)==len(v)==nrecords and u==v
 print(f'PASS {fmt}: 74 earlier foe/leaf/sand captures and all tagged states byte-exact, 240 controls')
n,m=pixels(a.baseline/'build',a.candidate/'build')
assert n==320 and m=={'side-arch.ppm':1415,'side-route.ppm':1022}
assert sum(f.read_bytes()==(a.candidate/'build'/f.name).read_bytes() for f in(a.baseline/'build').glob('*.ppm'))==318
print('PASS 320 full controller-suite images: 2 feline gait phase changes, 2437 local pixels, 318 byte-identical')

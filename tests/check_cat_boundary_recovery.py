"""Fresh native proofs after v151 recovery: floor guard only."""
from pathlib import Path
import argparse,hashlib,subprocess
p=argparse.ArgumentParser();p.add_argument('baseline',type=Path);p.add_argument('candidate',type=Path);a=p.parse_args()
assert a.candidate.is_dir()
def src(r):return {f.name:hashlib.sha256(f.read_bytes()).digest() for f in (r/'src').iterdir()if f.is_file()}
b,c=map(src,(a.baseline,a.candidate));assert b.keys()==c.keys() and {n for n in b if b[n]!=c[n]}=={'cat_scene.h'}
assert (a.baseline/'tests/psx_harness.c').read_bytes()==(a.candidate/'tests/psx_harness.c').read_bytes()
subprocess.run(['python',str(a.candidate/'tests/check_cat_floor_support.py')],check=True)
before=['CATBOUNDARY walk x -1969 y 0 z -173 collision 0 moved 179 blocked 0 idle polls 1','CATBOUNDARY jump x -2277 y 0 z -173 apex -132 collision 0','CATBOUNDARY retreat x -1947 y 0 z -173','PASS CATBOUNDARY walk/jump/retreat/reset']
after=['CATBOUNDARY walk x -1419 y 0 z -173 collision 51 moved 129 blocked 51 idle polls 1','CATBOUNDARY jump x -1419 y 0 z -173 apex -132 collision 27','CATBOUNDARY retreat x -1089 y 0 z -173','PASS CATBOUNDARY walk/jump/retreat/reset']
for fmt in ('exe','cue'):
 for r in (a.baseline,a.candidate):
  assert sum(l.startswith('PASS')for l in (r/'build'/f'test-{fmt}.log').read_text().splitlines())==240
 for mode,want in [('before',before),('after',after)]:
  d=a.candidate/'build'/f'catboundary-{mode}-{fmt}'
  ls=[l for l in (d/'trace.log').read_text().splitlines() if l.startswith(('CATBOUNDARY ','PASS CATBOUNDARY'))]
  assert ls==want
  for n in ['walk','jump','retreat']:
   f=d/f'catboundary-{n}.ppm';q=a.candidate/'build'/f'catboundary-{mode}-exe'/f.name
   assert f.is_file()and f.read_bytes()==q.read_bytes()
 for mode,tag in [('dayfoeloop','DAYFOELOOP '),('daylateleaves','DAYLATELEAVES ')]:
  d=[r/'build'/f'{mode}-{fmt}'for r in (a.baseline,a.candidate)]
  ns={f.name for f in d[0].glob(f'{mode}*.ppm')}
  assert len(ns)==32 and ns=={f.name for f in d[1].glob(f'{mode}*.ppm')}
  assert all((d[0]/n).read_bytes()==(d[1]/n).read_bytes() for n in ns)
  ls=[[l for l in (q/'trace.log').read_text().splitlines()if l.startswith(tag)]for q in d]
  assert len(ls[0])==256 and ls[0]==ls[1]
 print(f'PASS {fmt}: actual old walk/jump outside floor; new 117-unit margin, 51/27 blocked updates; apex, retreat/reset retained; unchanged 64 prior views and 512 native states; 240 each')
d=[r/'build' for r in (a.baseline,a.candidate)]
ns={f.name for f in d[0].glob('*.ppm')}
assert len(ns)==320 and ns=={f.name for f in d[1].glob('*.ppm')}
assert all((d[0]/n).read_bytes()==(d[1]/n).read_bytes()for n in ns)
print('PASS all 320 fresh controller-suite images byte-identical; only cat_scene.h guest changes')

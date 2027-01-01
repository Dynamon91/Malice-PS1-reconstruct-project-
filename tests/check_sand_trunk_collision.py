"""Fresh proof of Area 7 trunk-solid correction, with preserved regressions."""
from pathlib import Path
import argparse,hashlib,re,subprocess
p=argparse.ArgumentParser();p.add_argument('baseline',type=Path);p.add_argument('candidate',type=Path);p.add_argument('vertex_probe',type=Path);a=p.parse_args()
def src(r):return {f.name:hashlib.sha256(f.read_bytes()).digest() for f in (r/'src').iterdir()if f.is_file()}
b,c=map(src,(a.baseline,a.candidate));assert b.keys()==c.keys() and {n for n in b if b[n]!=c[n]}=={'sand_scene.h'}
assert (a.baseline/'tests/psx_harness.c').read_bytes()==(a.candidate/'tests/psx_harness.c').read_bytes()
subprocess.run(['python',str(a.candidate/'tests/check_sand_trunk_geometry.py'),str(a.baseline),str(a.candidate),str(a.vertex_probe)],check=True)
before=['SANDTRUNK approach x 0 y 0 z 610','SANDTRUNK side x -510 y 0 z 610','SANDTRUNK walk x -510 y 0 z 2190 collision 0','SANDTRUNK jump x -510 y 0 z 2460 apex -121 collision 0','SANDTRUNK retreat x -510 y 0 z 2160','PASS SANDTRUNK walk/jump/retreat/reset']
after=['SANDTRUNK approach x 0 y 0 z 610','SANDTRUNK side x -510 y 0 z 610','SANDTRUNK walk x -510 y 0 z 1870 collision 32','SANDTRUNK jump x -510 y 0 z 1870 apex -121 collision 27','SANDTRUNK retreat x -510 y 0 z 1570','PASS SANDTRUNK walk/jump/retreat/reset']
for fmt in ('exe','cue'):
 for r in (a.baseline,a.candidate):
  assert sum(l.startswith('PASS')for l in (r/'build'/f'test-{fmt}.log').read_text().splitlines())==240
 for mode,want in [('before',before),('after',after)]:
  d=a.candidate/'build'/f'sandtrunkcollision-{mode}-{fmt}'
  ls=[l for l in (d/'trace.log').read_text().splitlines() if l.startswith(('SANDTRUNK ','PASS SANDTRUNK'))];assert ls==want
  for n in ['walk','jump','retreat']:
   f=d/f'sandtrunkcollision-{n}.ppm';q=a.candidate/'build'/f'sandtrunkcollision-{mode}-exe'/f.name
   assert f.is_file()and f.read_bytes()==q.read_bytes()
 for mode,tag,num in [('dayfoeloop','DAYFOELOOP ',32),('daylateleaves','DAYLATELEAVES ',32),('catboundary-after','CATBOUNDARY ',3)]:
  d=[r/'build'/f'{mode}-{fmt}'for r in (a.baseline,a.candidate)]
  ns={f.name for f in d[0].glob('*.ppm')}
  assert len(ns)==num and ns=={f.name for f in d[1].glob('*.ppm')}
  assert all((d[0]/n).read_bytes()==(d[1]/n).read_bytes() for n in ns)
  ls=[[l for l in (q/'trace.log').read_text().splitlines()if l.startswith(tag)]for q in d];assert ls[0]==ls[1]
 tot=0;states=0;work=0
 for mode,tag,views,records,workdiff in [('sandplant','SANDPLANT',23,23,17),('sandrock','SANDROCK',21,279,10),('sandlight','SANDLIGHT',25,283,15),('sandrocklate','SANDROCKLATE',12,12,7)]:
  d=[r/'build'/f'{mode}-{fmt}'for r in (a.baseline,a.candidate)]
  ns={f.name for f in d[0].glob('*.ppm')};assert len(ns)==views and ns=={f.name for f in d[1].glob('*.ppm')}
  assert all((d[0]/n).read_bytes()==(d[1]/n).read_bytes() for n in ns)
  ls=[[l for l in (q/'trace.log').read_text().splitlines()if l.startswith(tag)]for q in d]
  assert len(ls[0])==len(ls[1])==records
  changes=[(u,v)for u,v in zip(*ls)if u!=v];assert len(changes)==workdiff
  assert all(re.sub(r' polys \d+$',' polys <work>',u)==re.sub(r' polys \d+$',' polys <work>',v)for u,v in changes)
  bs=[[l for l in (q/'trace.log').read_text().splitlines()if l.startswith('PASS '+tag)]for q in d];assert bs[0]==bs[1]
  tot+=views;states+=records;work+=workdiff
 assert (tot,states,work)==(81,597,49)
 print(f'PASS {fmt}: old walk to trunk center and jump through, new stop z1870 (32/27 blocked); apex -121, retreat/reset retained; 67 prior views exact; Area7 81 views and 597 gameplay records exact except 49 polys-only work differences; 240 each')
d=[r/'build' for r in (a.baseline,a.candidate)];ns={f.name for f in d[0].glob('*.ppm')}
assert len(ns)==320 and ns=={f.name for f in d[1].glob('*.ppm')}
assert all((d[0]/n).read_bytes()==(d[1]/n).read_bytes()for n in ns)
print('PASS all 320 fresh controller-suite images byte-identical; only sand_scene.h guest changes')

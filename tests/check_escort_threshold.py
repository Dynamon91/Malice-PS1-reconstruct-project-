"""Actual native threshold occlusion repro and local correction."""
from pathlib import Path
import argparse,hashlib,re
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','off','off_noalice','candidate_off'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v083/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,default=Path('release/v083/prep/candidate/tests/psx_harness.c'))
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--old082',type=Path)
p.add_argument('--skip-full',action='store_true')
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(old)==set(new) and {k for k in old if old[k]!=new[k]}=={'escort_scene.h'}
s=(a.source_baseline/'escort_scene.h').read_text();n=(a.source_current/'escort_scene.h').read_text()
i=n.index('/* C1396-1399: low carved blue border');j=n.index('static void escort_late_world(void){',i)
o=n[:i]+n[j:]
o=o.replace('// Low carved blue threshold borders, distinct from opening fluted columns.\n escort_threshold_rib(-1);escort_threshold_rib(1);','// Carved blue stone threshold; destination remains future work.\n escort_column(-275,4440,-65,650,95);escort_column(275,4440,-65,650,95);')
assert o==s
print('PASS only the two threshold pillar calls are replaced by low carved ribs; all gameplay, collision, original pillars and assets exact')
h=a.old_harness.read_text();q=a.new_harness.read_text();start=' if(argc>4&&!strcmp(argv[4],"escortthreshold")){';end=' if(argc>4&&!strcmp(argv[4],"menuatlas")){'
assert q.count(start)==1 and q[:q.index(start)]==h[:h.index(end)] and q[q.index(end):]==h[h.index(end):]
print('PASS only optional controller capture added; 240 test route statements exact')
s_off=s.replace('escort_column(-275,4440,-65,650,95);escort_column(275,4440,-65,650,95);','/* diagnostic: suppress threshold pillars only */')
assert (a.off.parent/'src/escort_scene.h').read_text()==s_off
assert (a.off_noalice.parent/'src/escort_scene.h').read_text()==s_off.replace('escort_npc_draw();alice_draw();day_health_hud();escort_dialog_draw();','escort_npc_draw();/* diagnostic: suppress Alice only */day_health_hud();escort_dialog_draw();')
assert (a.candidate_off.parent/'src/escort_scene.h').read_text()==n.replace('escort_threshold_rib(-1);escort_threshold_rib(1);','/* diagnostic: suppress threshold ribs only */')
for root,base in [(a.off,a.source_baseline),(a.off_noalice,a.source_baseline),(a.candidate_off,a.source_current)]:
 u,v=files(root.parent/'src'),files(base);assert set(u)==set(v) and {k for k in u if u[k]!=v[k]}=={'escort_scene.h'}
print('PASS independent actual threshold-only and Alice-off diagnostic source deltas')
def rgb(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def trace(d):return [l.rsplit(' polys ',1)[0] for l in (d/'trace.log').read_text().splitlines() if l.startswith('THRESHOLD ')]
for fmt in ('exe','cue'):
 roots=(a.baseline,a.capture_root,a.off,a.off_noalice,a.candidate_off)
 ds=[p/f'escortthreshold-{fmt}' for p in roots];b,c,off,na,co=ds
 t=[trace(d) for d in ds];assert len(t[0])==11 and all(x==t[0] for x in t)
 total=oldcount=newcount=diffsum=0
 for f in sorted(b.glob('*.ppm')):
  x,y,h,n,k=[rgb(d/f.name) for d in ds]
  assert np.array_equal(h,k),(fmt,f.name,'threshold-off environments differ')
  mask=(h!=n).any(2);old=int(((x==h).all(2)&mask).sum());new=int(((y==h).all(2)&mask).sum())
  total+=int(mask.sum());oldcount+=old;newcount+=new;diffsum+=int((x!=y).any(2).sum())
  if a.old082:
   u=rgb(a.old082/f'escortthreshold-{fmt}'/f.name);assert int(((u==h).all(2)&mask).sum())==old
  for root,im in zip(roots,(x,y,h,n,k)):
   assert np.array_equal(im,rgb(root/f'escortthreshold-{"cue" if fmt=="exe" else "exe"}'/f.name))
  print(f'PASS {fmt} {f.stem}: visible Alice reference pixels {old} -> {new} of {int(mask.sum())}')
 assert (total,oldcount,newcount)==(54210,40491,54198)
 print(f'PASS {fmt}: 11 matched real-controller views; 54,198 of 54,210 reference-visible Alice pixels preserved vs 40,491 before (12 local pixels remain); threshold-off backgrounds exact; health, landings, escort, wall counters exact; {diffsum} changed image pixels')
if not a.skip_full:
 for fmt in ('exe','cue'):
  log=(a.capture_root/f'test-{fmt}.log').read_text()
  assert sum(l.startswith('PASS') for l in log.splitlines())==240
  for phrase in ('PASS C witch 600 VBlanks, updates 300 max polygons 1287 overflow 0','PASS C pond 600 VBlanks, updates 300 max polygons 934 overflow 0','PASS C daylight 600 VBlanks updates 150 max polygons 1437 overflow 0','PASS C raised stone threshold reached, no inferred nest delivery','PASS C blue carved interior and further raised threshold','PASS C second encounter produces observed 5/5 to 4/5 change','PASS C selector replay restores escort opening and all local state'):
   assert phrase in log,phrase
  print(f'PASS {fmt}: 240 controls and prior budgets retained')

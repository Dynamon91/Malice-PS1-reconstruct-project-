"""Native raised blue cap geometry, view-scale color and preserved controls."""
from pathlib import Path
import argparse,hashlib,math
from PIL import Image
import numpy as np
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path);p.add_argument('old_cap',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v071/verify/src'))
p.add_argument('--source-frames',type=Path)
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--order-candidates',nargs=2,type=Path)
a=p.parse_args()
root=Path(__file__).resolve().parents[1]
def rgb(p):return np.array(Image.open(p).convert('RGB')).astype(np.int32)
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
before,after=files(a.source_baseline),files(a.source_current)
assert set(before)==set(after) and {k for k in before if before[k]!=after[k]}=={'cat_pond.h'}
old=(a.source_baseline/'cat_pond.h').read_text();new=(a.source_current/'cat_pond.h').read_text()
m='static void pond_lily_draw(void)'
assert old[:old.index(m)].replace('static void pond_init_shore(void);','static void pond_init_shore(void);\nstatic void pond_init_cap(void);').replace('pond_init_lilies();pond_init_shore();RECT','pond_init_lilies();pond_init_shore();pond_init_cap();RECT')==new[:new.index('/* Raised blue mushroom')]
assert old[old.index(m):old.index(' if(witch_mushrooms){\n  int x=-5410',old.index(m))]==new[new.index(m):new.index(' if(witch_mushrooms)pond_cap_draw();',new.index(m))]
assert old[old.index('static void pond_green_shape'):]==new[new.index('static void pond_green_shape'):]
print('PASS only local visual cap code changes; exact all native texture arrays, water/shore/lily geometry, cap support, collisions and wet rules')
def blue(f):
 r,g,b=f.transpose(2,0,1);return (b>=24)&(b>r*1.25)&(b>g*1.15)
def sourcepx(f):
 r,g,b=f.transpose(2,0,1);m=(b>r*1.6)&(b>g*1.6)&(b>28)
 return f[m]
quantiles=[10,25,50,75,90]
dark=np.array([[0,0,36],[0,0,43],[4,0,52],[9,0,61],[12,0,79]])
close=np.array([[26,0,167],[45,0,176],[58,0,188],[68,0,201],[78,0,226]])
if a.source_frames:
 src=lambda sec:np.array(Image.open(a.source_frames/f'C{sec}.png').convert('RGB').resize((320,240),Image.Resampling.LANCZOS)).astype(np.int32)
 obs=[]
 for s,(x,y,X,Y) in [(438,(135,45,280,130)),(440,(99,0,215,92)),(444,(140,32,280,130))]:
  obs.append(sourcepx(src(s)[y:Y,x:X]))
 assert len(np.concatenate(obs))==9034 and np.array_equal(np.percentile(np.concatenate(obs),quantiles,axis=0),dark)
 cp=sourcepx(src(446)[125:240,:190]);assert len(cp)==8669 and np.array_equal(np.percentile(cp,quantiles,axis=0),close)
def artifact(f):
 r,g,b=f.transpose(2,0,1);m=(b>r*1.4)&(b>g*1.3)&(b>=32)&(b<96);m[:145]=False;m[186:]=False;m[:,:105]=False;m[:,201:]=False
 return int(m.sum())
if a.order_candidates:
 ai,af=[artifact(rgb(p)) for p in a.order_candidates];assert (ai,af)==(569,50)
 print('PASS matched intermediate cap candidate: local dark-overlap mask 569->50 after cap-side-only ordering correction')
for fmt in ('exe','cue'):
 for mode,base,nfiles,nchanged,expected in [('pondmodel',a.baseline,16,15,44624),('pondcap',a.old_cap,12,12,35717)]:
  b=base/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}';o=(b/'trace.log').read_text();n=(c/'trace.log').read_text()
  prefix='PONDMODEL ' if mode=='pondmodel' else 'PONDCAP '
  rec=lambda s:[x.rsplit(' polys ',1)[0] for x in s.splitlines() if x.startswith(prefix)]
  assert rec(o)==rec(n) and len(rec(n))==nfiles
  assert 'PASS C pond 600 VBlanks, updates 300 max polygons 862 overflow 0' in o
  assert 'PASS C pond 600 VBlanks, updates 300 max polygons 886 overflow 0' in n
  if mode=='pondmodel':
   for pref,num in [('PONDRIM ',80),('PONDSHORE ',40)]:
    rows=lambda s:[x for x in s.splitlines() if x.startswith(pref)]
    assert len(rows(n))==num and rows(o)==rows(n)
  else:
   r=[list(map(int,l.split()[1:])) for l in n.splitlines() if l.startswith('CAPRIM ')]
   assert len(r)==16 and [x[0] for x in r]==list(range(16))
   pts=[(x[1]+5410,x[3]-5940) for x in r];margins=[]
   for (x,z),(X,Z) in zip(pts,pts[1:]+pts[:1]):
    cross=x*Z-X*z;dx=X-x;dz=Z-z
    assert cross>0 and cross**2>=120**2*(dx**2+dz**2)
    margins.append(cross/math.hypot(dx,dz)-120)
   assert min(margins)>15.5
   assert all(-108<=x[2]<=-102 and x[5]>x[2] and x[8]>x[5] for x in r)
   stem=[list(map(int,l.split()[1:])) for l in n.splitlines() if l.startswith('CAPSTEM ')]
   assert len(stem)==24 and [x[3] for x in stem[::8]]==[-18,-53,-85]
   print(f'PASS {fmt}: actual native cache 16 top edges (minimum support clearance {min(margins):.2f}), 48 rim points and 24 stem points')
  fs=sorted(c.glob(f'{mode}-*.ppm'));assert len(fs)==nfiles
  changed=0;count=0
  for f in fs:
   oldim,newim=rgb(b/f.name),rgb(f);m=(oldim!=newim).any(2)
   assert not (m&~(blue(oldim)|blue(newim))).any(),f
   assert np.array_equal(newim,rgb(a.capture_root/f'{mode}-{"cue" if fmt=="exe" else "exe"}'/f.name))
   count+=bool(m.any());changed+=int(m.sum())
  assert (count,changed)==(nchanged,expected)
  print(f'PASS {fmt}: {mode} {nfiles} matched controller views, {changed} changed native pixels within combined blue/cyan cap masks; other pixels exact')
 quant=[]
 for d in (a.baseline/f'pondmodel-{fmt}',a.capture_root/f'pondmodel-{fmt}'):
  quant.append(np.percentile(sourcepx(rgb(d/'pondmodel-lily2.ppm')[18:69,120:195]),quantiles,axis=0))
 err=[float(abs(x-dark).sum()) for x in quant];assert err==[526.,42.],err
 quant=[]
 for d in (a.old_cap/f'pondcap-{fmt}',a.capture_root/f'pondcap-{fmt}'):
  quant.append(np.percentile(sourcepx(rgb(d/'pondcap-zoom-1.ppm')[90:190,100:200]),quantiles,axis=0))
 err2=[float(abs(x-close).sum()) for x in quant];assert err2==[518.,144.],err2
 print(f'PASS {fmt}: selected dark cap palette distance 526->42; selected bright close top palette distance 518->144 (local source measures)')
 eold=a.baseline/f'pondedge-{fmt}';enew=a.capture_root/f'pondedge-{fmt}'
 ed=lambda d:[x for x in (d/'trace.log').read_text().splitlines() if x.startswith('PONDEDGE ')]
 assert ed(eold)==ed(enew)==['PONDEDGE x-4444 y-18 z5954 wet 0 contacts 1 landings 1 frame 9725 overflow 0']
 o,n=rgb(eold/'pondedge-land.ppm'),rgb(enew/'pondedge-land.ppm');m=(o!=n).any(2)
 assert m.sum()==533 and not (m&~(blue(o)|blue(n))).any()
 print(f'PASS {fmt}: held-out short jump exact; 533 distant-cap pixels differ, all other pixels exact')
 total=0
 for mode,wanted in [('catframe',52),('catmodel',8),('catground',4),('cattrunk',8),('catreplay',2),('forestreplay',2),('horizon',26),('witchpath',16),('witchactor',12),('witch-idle',32)]:
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}';fs=list(b.glob('*.ppm'));assert len(fs)==wanted
  for f in fs:assert np.array_equal(rgb(f),rgb(c/f.name)),f
  total+=len(fs)
 for side in ('left','right'):
  f=a.baseline/f'witch-entry/{side}-{fmt}/view.ppm';q=a.capture_root/f'witch-entry/{side}-{fmt}/view.ppm'
  assert np.array_equal(rgb(f),rgb(q));total+=1
 assert total==164
 print(f'PASS {fmt}: all {total} earlier native gameplay, conversations, idle, lateral, camera/flight views pixel-identical')
 for f in (a.baseline/f'menuatlas-{fmt}').glob('*.ppm'):
  assert np.array_equal(rgb(f),rgb(a.capture_root/f'menuatlas-{fmt}'/f.name)),f
 print(f'PASS {fmt}: all 14 native menu/return views exact')
 log=(a.capture_root/f'test-{fmt}.log').read_text()
 assert sum(x.startswith('PASS') for x in log.splitlines())==240
 for s in ('PASS C witch 600 VBlanks, updates 300 max polygons 1274 overflow 0','PASS C daylight 600 VBlanks updates 150 max polygons 1437 overflow 0','bird approach move: 232 VBlanks, 45 simulation updates, x1485 z5583 y-310','PASS C pond 600 VBlanks, updates 300 max polygons 886 overflow 0'):
  assert s in log
 print(f'PASS {fmt}: 240 controls, all benchmark update thresholds unchanged, zero overflows')

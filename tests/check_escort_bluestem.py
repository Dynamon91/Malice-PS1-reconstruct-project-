"""Actual native C1423–1426 blue-stalk model isolation."""
from pathlib import Path
import argparse,hashlib
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','old_off','new_off'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v090/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,default=Path('release/v090/bloom-prep/backface/tests/psx_harness.c'))
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--source-frames',type=Path,default=Path('build/v091-stem-ref'))
p.add_argument('--packet-baseline',type=Path,default=Path('release/v090/bloom-prep/backface/build'))
p.add_argument('--baseline-full',type=Path)
p.add_argument('--skip-full',action='store_true')
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(old)==set(new) and {k for k in old if old[k]!=new[k]}=={'escort_scene.h'}
s=(a.source_baseline/'escort_scene.h').read_text();n=(a.source_current/'escort_scene.h').read_text()
i=s.index('static void escort_blue_stem(');j=s.index('static void escort_final_green(',i)
k=n.index('// C1423–1426.50:');l=n.index('static void escort_final_green(',k)
assert s[:i]==n[:k] and s[j:]==n[l:]
assert 'static void escort_blue_stem(int x,int z,int base){' in n[k:l]
print('PASS only the single blue stem model changes; all placements, gameplay, collision and other models exact')
h=a.old_harness.read_text();q=a.new_harness.read_text();start=' if(argc>4&&!strcmp(argv[4],"escortbluestem")){';end=' if(argc>4&&!strcmp(argv[4],"menuatlas")){'
assert q.count(start)==1 and q[:q.index(start)]==h[:h.index(end)] and q[q.index(end):]==h[h.index(end):]
print('PASS optional controller mode only; old 240 and packet route statements exact')
for base,original,off in [(a.source_baseline,s,a.old_off.parent/'src'),(a.source_current,n,a.new_off.parent/'src')]:
 b=files(base);m=files(off);assert set(b)==set(m) and {k for k in b if b[k]!=m[k]}=={'escort_scene.h'}
 f='static void escort_blue_stem(int x,int z,int base){'
 assert (off/'escort_scene.h').read_text()==original.replace(f,f+'\n return; /* diagnostic: suppress blue stem only */',1)
print('PASS actual independent old/new stem-off source deltas')
def rgb(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def widths(m):
 if not m.any():return None
 y,x=np.where(m);y0,y1=y.min(),y.max();height=y1-y0+1
 def quant(a,b):
  w=m[y0+int(a*height):y0+int(b*height)].sum(1);w=w[w>0];return None if not len(w) else tuple(np.percentile(w,[50,90]).round(1))
 return (int(m.sum()),height,quant(.25,.55),quant(.65,1))
im=rgb(a.source_frames/'1413-027.png')[0:486,490:622]
r,g,b=im.transpose(2,0,1);m=(b>45)&(b>r*1.35)&(b>g*1.12)
print('SOURCE later C1426 close crop: blue support, height, mid and lower row widths p50/p90:',widths(m),'widened lower base and narrow bent shaft. This is a local motif, not overall fidelity.')
source_ratio=widths(m)[3][1]/widths(m)[2][1]
def trace(d):return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith('ESCORTBLUESTEM ')]
def bench(d):return next(l for l in (d/'trace.log').read_text().splitlines() if l.startswith('PASS ESCORTBLUESTEM 600'))
for fmt in ('exe','cue'):
 roots=(a.baseline,a.capture_root,a.old_off,a.new_off);dirs=[p/f'escortbluestem-{fmt}' for p in roots];b,c,oo,no=dirs
 rows=[trace(d) for d in dirs]
 state=lambda rows:[s.rsplit(' polys ',1)[0] for s in rows]
 assert all(state(r)==state(rows[0]) for r in rows)
 for d in dirs:assert 'updates 100' in bench(d) and 'overflow 0' in bench(d)
 print('PASS',fmt,'benchmark',bench(b),'=>',bench(c))
 total=changed=0;fs=sorted(b.glob('*.ppm'));assert len(fs)==len(rows[0])
 for f in fs:
  x,y,h,k=[rgb(d/f.name) for d in dirs];assert np.array_equal(h,k),f
  diff=(x!=y).any(2);u=(x!=h).any(2)|(y!=k).any(2);assert not (diff&~u).any(),f
  total+=int(diff.sum());changed+=int(diff.any())
  for d,im in zip(roots,(x,y,h,k)):assert np.array_equal(im,rgb(d/f'escortbluestem-{"cue" if fmt=="exe" else "exe"}'/f.name)),(d,f)
  if f.stem in ('escortbluestem-side','escortbluestem-side-close','escortbluestem-orbit-0','escortbluestem-orbit-1','escortbluestem-orbit-2','escortbluestem-orbit-3'):
   print(f'PASS {fmt} {f.stem}: old vs new local silhouette width stats {widths((x!=h).any(2))} -> {widths((y!=k).any(2))}')
  if f.stem=='escortbluestem-side-close':
   o,n=widths((x!=h).any(2)),widths((y!=k).any(2))
   oldratio,newratio=o[3][1]/o[2][1],n[3][1]/n[2][1]
   assert abs(newratio-source_ratio)<abs(oldratio-source_ratio)
   print(f'PASS {fmt} lower/mid p90 width ratio {oldratio:.2f} -> {newratio:.2f}; selected source crop {source_ratio:.2f}, perspective not identical')
 print(f'PASS {fmt}: {len(fs)} matched controller views, {changed} changed; all {total:,} changed pixels confined to actual blue stem support; stem-off backgrounds and gameplay exact')
if not a.skip_full:
 for fmt in ('exe','cue'):
  log=(a.capture_root/f'test-{fmt}.log').read_text()
  assert sum(l.startswith('PASS') for l in log.splitlines())==240
  for phrase in ('PASS C witch 600 VBlanks, updates 300 max polygons 1287 overflow 0','PASS C pond 600 VBlanks, updates 300 max polygons 934 overflow 0','PASS C daylight 600 VBlanks updates 150 max polygons 1437 overflow 0','PASS C luminous angular green form approached without invented effect','PASS C last local lower passage reached at unchanged 4/5','PASS C local final boundary retains control and HP, no quest-success trigger'):
   assert phrase in log,phrase
  d=a.capture_root/f'escortpacket-{fmt}';b=a.packet_baseline/f'escortpacket-{fmt}'
  lines=lambda p,tag:[l.split() for l in (p/'trace.log').read_text().splitlines() if l.startswith(tag)]
  old=lines(b,'PACKET ');new=lines(d,'PACKET ');assert len(old)==len(new)==2816 and [r[:7] for r in old]==[r[:7] for r in new]
  assert all(int(r[-1])==0 for r in new) and lines(d,'PACKETTOTAL ')==[['PACKETTOTAL','overflow','0','cap','114688']]
  r=rgb(b/'escortpacket-interior-center-008.ppm')[11:43,18:82];rr,gg,bb=r.transpose(2,0,1);m=((rr>100)&(rr>gg*1.6)&(rr>bb*1.8))|((rr>100)&(gg>100)&(bb>110));assert int(m.sum())==615
  fs=sorted(d.glob('*.ppm'));assert len(fs)==352
  for f in fs:assert ((rgb(f)[11:43,18:82]==r).all(2)&m).sum()==615
  print(f'PASS {fmt}: full 240 controls, all 2816 camera-stress frames zero drop, peak {max(int(r[8]) for r in new)} of114688 bytes, all 352 HUD masks exact')
  d=a.capture_root/f'escortfirstpacket-{fmt}';b=a.packet_baseline/f'escortfirstpacket-{fmt}'
  old=lines(b,'PACKET ');new=lines(d,'PACKET ');assert len(old)==len(new)==256 and [r[:7] for r in old]==[r[:7] for r in new] and all(int(r[-1])==0 for r in new)
  fs=sorted(d.glob('*.ppm'));assert len(fs)==32
  for f in fs:assert ((rgb(f)[11:43,18:82]==r).all(2)&m).sum()==615
  print(f'PASS {fmt}: additional 256 first-bloom stress updates zero drop, 32 HUD masks exact')
if a.baseline_full:
 paths=sorted(x for x in a.capture_root.glob('*.ppm') if not x.name.startswith('escort-') and (a.baseline_full/x.name).is_file());assert len(paths)>100
 diff=[x.name for x in paths if x.read_bytes()!=(a.baseline_full/x.name).read_bytes()];assert not diff,diff
 print(f'PASS {len(paths)} matching full-suite non-Area13 capture files byte-identical across old/new build')

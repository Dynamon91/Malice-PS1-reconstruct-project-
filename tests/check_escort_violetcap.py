"""Actual native C1457.5–1462 violet-cap plant isolation."""
from pathlib import Path
import argparse,hashlib
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','old_off','new_off'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v091/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,default=Path('release/v091/stem-prep/side-candidate/tests/psx_harness.c'))
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--source-frames',type=Path,default=Path('build/v091-stem-ref'))
p.add_argument('--packet-baseline',type=Path,default=Path('release/v091/stem-prep/side-candidate/build'))
p.add_argument('--baseline-full',type=Path)
p.add_argument('--skip-full',action='store_true')
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(old)==set(new) and {k for k in old if old[k]!=new[k]}=={'escort_scene.h'}
s=(a.source_baseline/'escort_scene.h').read_text();n=(a.source_current/'escort_scene.h').read_text()
i=s.index('static void escort_last_cap(');j=s.index('static void escort_last_arch(',i)
k=n.index('// C1457.5–1462:');l=n.index('static void escort_last_arch(',k)
assert s[:i]==n[:k] and s[j:]==n[l:]
assert 'static void escort_last_cap(void){' in n[k:l]
print('PASS only the single final violet plant model changes; all placements, gameplay, collision and other models exact')
h=a.old_harness.read_text();q=a.new_harness.read_text();start=' if(argc>4&&!strcmp(argv[4],"escortvioletcap")){';end=' if(argc>4&&!strcmp(argv[4],"menuatlas")){'
assert q.count(start)==1 and q[:q.index(start)]==h[:h.index(end)] and q[q.index(end):]==h[h.index(end):]
print('PASS optional controller mode only; old 240 and packet route statements exact')
for base,original,off in [(a.source_baseline,s,a.old_off.parent/'src'),(a.source_current,n,a.new_off.parent/'src')]:
 b=files(base);m=files(off);assert set(b)==set(m) and {k for k in b if b[k]!=m[k]}=={'escort_scene.h'}
 f='static void escort_last_cap(void){'
 assert (off/'escort_scene.h').read_text()==original.replace(f,f+'\n return; /* diagnostic: suppress final violet plant only */',1)
print('PASS actual independent old/new plant-off source deltas')
def rgb(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def cap_ratio(im,support=None,roi=None):
 r,g,b=im.transpose(2,0,1);m=(b>55)&(b>r*1.3)&(b>g*1.3)&(g<80)
 if support is not None:m&=support
 if roi:
  m[:roi[0]]=False;m[roi[1]:]=False
 w=m.sum(1);m[w<.5*w.max()]=False
 y,x=np.where(m);return len(x),(x.max()-x.min()+1,y.max()-y.min()+1),(x.max()-x.min()+1)/(y.max()-y.min()+1)
source=cap_ratio(rgb(a.source_frames/'1455-007.png')[85:168,850:954])
print('SOURCE later C1458 full violet head selected blue support and wide-row bbox:',source,'not whole-game fidelity')
def trace(d):return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith('ESCORTVIOLETCAP ')]
def bench(d):return next(l for l in (d/'trace.log').read_text().splitlines() if l.startswith('PASS ESCORTVIOLETCAP 600'))
for fmt in ('exe','cue'):
 roots=(a.baseline,a.capture_root,a.old_off,a.new_off);dirs=[p/f'escortvioletcap-{fmt}' for p in roots];b,c,oo,no=dirs
 rows=[trace(d) for d in dirs]
 state=lambda rows:[s.rsplit(' polys ',1)[0] for s in rows]
 assert all(state(r)==state(rows[0]) for r in rows)
 b0,c0=bench(b),bench(c)
 assert b0.split('updates ')[1].split(' ')[0]==c0.split('updates ')[1].split(' ')[0]
 assert 'overflow 0' in b0 and 'overflow 0' in c0
 print('PASS',fmt,'benchmark',b0,'=>',c0)
 total=changed=0;fs=sorted(b.glob('*.ppm'));assert len(fs)==len(rows[0])
 for f in fs:
  x,y,h,k=[rgb(d/f.name) for d in dirs];assert np.array_equal(h,k),f
  diff=(x!=y).any(2);u=(x!=h).any(2)|(y!=k).any(2);assert not (diff&~u).any(),f
  total+=int(diff.sum());changed+=int(diff.any())
  for d,im in zip(roots,(x,y,h,k)):assert np.array_equal(im,rgb(d/f'escortvioletcap-{"cue" if fmt=="exe" else "exe"}'/f.name)),(d,f)
  roi={'escortvioletcap-final-flowers':(16,51),'escortvioletcap-approach':(20,60),'escortvioletcap-near':(28,69)}.get(f.stem)
  if roi:
   o,n=cap_ratio(x,(x!=h).any(2),roi),cap_ratio(y,(y!=k).any(2),roi)
   assert abs(n[2]-source[2])<abs(o[2]-source[2]),(f,o,n)
   print(f'PASS {fmt} {f.stem}: local violet head wide-row aspect {o[2]:.2f} -> {n[2]:.2f}; selected source crop {source[2]:.2f}, perspective not identical')
 print(f'PASS {fmt}: {len(fs)} matched controller views, {changed} changed; all {total:,} changed pixels confined to actual final violet plant support; plant-off backgrounds and gameplay exact')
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

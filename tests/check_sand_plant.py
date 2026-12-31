"""Actual native C858–861 orange-green plant reconstruction proof."""
from pathlib import Path
import argparse,hashlib
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','old_off','new_off'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v094/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,default=Path('release/v094/trunk-prep/organic/tests/psx_harness.c'))
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--source-frames',type=Path,default=Path('build/v095-sand-ref'))
p.add_argument('--packet-baseline',type=Path,default=Path('release/v094/trunk-prep/organic/build'))
p.add_argument('--baseline-full',type=Path)
p.add_argument('--skip-full',action='store_true')
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(old)==set(new) and {k for k in old if old[k]!=new[k]}=={'sand_scene.h'}
s=(a.source_baseline/'sand_scene.h').read_text();n=(a.source_current/'sand_scene.h').read_text()
i=s.index('static void sand_plant_draw(');j=s.index('// Observed ochre clearing',i)
k=n.index('// Local native Gouraud plant facets');l=n.index('// Observed ochre clearing',k)
assert s[:i]==n[:k] and s[j:]==n[l:]
assert 'int x=65,z=2250,y=-220;' in n[k:l]
print('PASS only the local orange-green plant draw helper changes; root, gameplay, collision and other models exact')
h=a.old_harness.read_text();q=a.new_harness.read_text();start=' if(argc>4&&!strcmp(argv[4],"sandplant")){';end=' if(argc>4&&!strcmp(argv[4],"menuatlas")){'
assert q.count(start)==1 and q[:q.index(start)]==h[:h.index(end)] and q[q.index(end):]==h[h.index(end):]
print('PASS optional real controller mode only; old 240 and packet route statements exact')
for base,original,off in [(a.source_baseline,s,a.old_off.parent/'src'),(a.source_current,n,a.new_off.parent/'src')]:
 b=files(base);m=files(off);assert set(b)==set(m) and {k for k in b if b[k]!=m[k]}=={'sand_scene.h'}
 f='static void sand_plant_draw(void){'
 assert (off/'sand_scene.h').read_text()==original.replace(f,f+'\n return; /* diagnostic: suppress orange-green plant only */',1)
print('PASS actual independent old/new plant-off source deltas')
def rgb(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def orange(im):
 r,g,b=im.transpose(2,0,1);return (r>130)&(r>g*1.1)&(g>b*1.2)&(g>55)
def bbox(m):
 y,x=np.where(m);return (len(x),int(x.max()-x.min()+1),int(y.max()-y.min()+1))
source=[]
for f,box in [('C858.png',(306,70,405,190)),('C861.png',(300,32,418,180))]:
 im=rgb(a.source_frames/f);x0,y0,x1,y1=box;im=im[y0:y1,x0:x1];o=bbox(orange(im));source.append(o[1]/o[2]);print('SOURCE',f,'local orange head support/count/width/height',o,'ratio',round(source[-1],3))
tar=sum(source)/len(source)
print('SOURCE selected head aspect only; broad folded green leaves and striped bulb observed; different perspective, no identity or global fidelity claim')
def trace(d):return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith('SANDPLANT ')]
def bench(d):return next(l for l in (d/'trace.log').read_text().splitlines() if l.startswith('PASS SANDPLANT 600'))
def lines(p,tag):return [l.split() for l in (p/'trace.log').read_text().splitlines() if l.startswith(tag)]
for fmt in ('exe','cue'):
 roots=(a.baseline,a.capture_root,a.old_off,a.new_off);dirs=[p/f'sandplant-{fmt}' for p in roots];b,c,oo,no=dirs
 rows=[trace(d) for d in dirs];state=lambda rows:[s.rsplit(' polys ',1)[0] for s in rows]
 assert all(state(r)==state(rows[0]) for r in rows)
 for d in dirs:assert 'updates 120' in bench(d) and 'overflow 0' in bench(d),bench(d)
 print('PASS',fmt,'benchmark',bench(b),'=>',bench(c))
 total=changed=0;fs=sorted(b.glob('*.ppm'));assert len(fs)==len(rows[0]) and len(fs)==23
 for f in fs:
  x,y,h,k=[rgb(d/f.name) for d in dirs];assert np.array_equal(h,k),f
  diff=(x!=y).any(2);u=(x!=h).any(2)|(y!=k).any(2);assert not (diff&~u).any(),f
  total+=int(diff.sum());changed+=int(diff.any())
  for d,im in zip(roots,(x,y,h,k)):assert np.array_equal(im,rgb(d/f'sandplant-{"cue" if fmt=="exe" else "exe"}'/f.name)),(d,f)
  if f.stem=='sandplant-ramp':
   o,n=bbox(orange(x)&(x!=h).any(2)),bbox(orange(y)&(y!=k).any(2))
   ro,rn=o[1]/o[2],n[1]/n[2]
   assert abs(rn-tar)<abs(ro-tar),(ro,rn,tar)
   print(f'PASS {fmt} ramp orange head aspect {ro:.2f} -> {rn:.2f}; selected source crop mean {tar:.2f}, perspective differs')
 print(f'PASS {fmt}: {len(fs)} matched controller views, {changed} changed; all {total:,} changes confined to actual plant support; plant-off backgrounds and gameplay exact')
 old=lines(b,'SANDPACKET ');new=lines(c,'SANDPACKET ');assert len(old)==len(new)==256 and [r[:5] for r in old]==[r[:5] for r in new] and all(int(r[-1])==0 for r in new)
 r=rgb(b/'sandplant-ramp.ppm')[11:43,18:82];rr,gg,bb=r.transpose(2,0,1);m=((rr>100)&(rr>gg*1.6)&(rr>bb*1.8))|((rr>100)&(gg>100)&(bb>110))
 fs=sorted(c.glob('sandplant-orbit-*.ppm'));assert len(fs)==16
 for f in fs:assert ((rgb(f)[11:43,18:82]==r).all(2)&m).sum()==m.sum(),f
 print(f'PASS {fmt}: 256 normal/close Area7 orbit updates, zero rejects, peak {max(int(r[6]) for r in new)} of114688, all16 HUD masks exact')
if not a.skip_full:
 for fmt in ('exe','cue'):
  log=(a.capture_root/f'test-{fmt}.log').read_text();assert sum(l.startswith('PASS') for l in log.splitlines())==240
  for phrase in ('PASS C witch 600 VBlanks, updates 300 max polygons 1287 overflow 0','PASS C pond 600 VBlanks, updates 300 max polygons 934 overflow 0','PASS C daylight 600 VBlanks updates 150 max polygons 1437 overflow 0','PASS C orange-green plant approach, no unverified damage or reward','PASS C local boundary, no invented next map or forced crash'):
   assert phrase in log,phrase
  d=a.capture_root/f'escortpacket-{fmt}';b=a.packet_baseline/f'escortpacket-{fmt}'
  old=lines(b,'PACKET ');new=lines(d,'PACKET ');assert len(old)==len(new)==2816 and old==new
  assert all(int(r[-1])==0 for r in new) and lines(d,'PACKETTOTAL ')==[['PACKETTOTAL','overflow','0','cap','114688']]
  r=rgb(b/'escortpacket-interior-center-008.ppm')[11:43,18:82];rr,gg,bb=r.transpose(2,0,1);m=((rr>100)&(rr>gg*1.6)&(rr>bb*1.8))|((rr>100)&(gg>100)&(bb>110));assert int(m.sum())==615
  fs=sorted(d.glob('*.ppm'));assert len(fs)==352
  for f in fs:assert ((rgb(f)[11:43,18:82]==r).all(2)&m).sum()==615
  print(f'PASS {fmt}: full 240 controls, all2816 Area13 stress frames exact counters and zero drop, all352 HUD masks exact')
  d=a.capture_root/f'escortfirstpacket-{fmt}';b=a.packet_baseline/f'escortfirstpacket-{fmt}'
  old=lines(b,'PACKET ');new=lines(d,'PACKET ');assert len(old)==len(new)==256 and old==new and all(int(r[-1])==0 for r in new)
  fs=sorted(d.glob('*.ppm'));assert len(fs)==32
  for f in fs:assert ((rgb(f)[11:43,18:82]==r).all(2)&m).sum()==615
  print(f'PASS {fmt}: additional256 first bloom stress exact counters/zero drop,32 HUD masks exact')
if a.baseline_full:
 paths=sorted(x for x in a.capture_root.glob('*.ppm') if not x.name.startswith('sand-') and (a.baseline_full/x.name).is_file());assert len(paths)>100
 diff=[x.name for x in paths if x.read_bytes()!=(a.baseline_full/x.name).read_bytes()];assert not diff,diff
 print(f'PASS {len(paths)} matching full-suite non-Area7 captures byte-identical across old/new build')

"""Actual native pink bloom verification; no original geometry/fidelity claim."""
from pathlib import Path
import argparse,hashlib
import numpy as np
from PIL import Image
from scipy.ndimage import label,find_objects
p=argparse.ArgumentParser()
for v in ('baseline','old_off','new_off'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v089/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,default=Path('release/v089/verify/tests/psx_harness.c'))
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--source-frames',type=Path,default=Path('build/v090-bloom-ref'))
p.add_argument('--packet-baseline',type=Path,default=Path('release/v089/luminous-prep/candidate/build'))
p.add_argument('--baseline-full',type=Path)
p.add_argument('--skip-full',action='store_true')
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(old)==set(new) and {k for k in old if old[k]!=new[k]}=={'escort_scene.h'}
s=(a.source_baseline/'escort_scene.h').read_text();n=(a.source_current/'escort_scene.h').read_text()
i=s.index('static void escort_pink(');j=s.index('/* C1396-1399:',i)
k=n.index('// C1391–1395/C1415/C1430:');l=n.index('/* C1396-1399:',k)
assert s[:i]==n[:k]
other=s[j:]
for base,count in [(-185,1),(-290,2)]:
 old_call=f'box(x,{base},z,7,{base}-h-24,7,0xb65a6a);escort_pink(x,z,h,38+(i&1)*7);'
 assert other.count(old_call)==count
 other=other.replace(old_call,f'escort_bloom(x,z,{base},h,38+(i&1)*7);')
assert other==n[l:]
print('PASS only the local stem/head geometry and three original call sites change; positions, radius arguments, gameplay, other actors, collision and path unchanged')
h=a.old_harness.read_text();q=a.new_harness.read_text();start=' if(argc>4&&!strcmp(argv[4],"escortbloom")){';end=' if(argc>4&&!strcmp(argv[4],"menuatlas")){'
assert q.count(start)==1 and q[:q.index(start)]==h[:h.index(end)] and q[q.index(end):]==h[h.index(end):]
print('PASS optional controller mode only; old 240 and packet route statements exact')
for base,original,off in [(a.source_baseline,s,a.old_off.parent/'src'),(a.source_current,n,a.new_off.parent/'src')]:
 b=files(base);m=files(off);assert set(b)==set(m) and {k for k in b if b[k]!=m[k]}=={'escort_scene.h'}
 for z,num in [(-185,1),(-290,2)]:
  f=f'escort_bloom(x,z,{z},h,38+(i&1)*7);' if base==a.source_current else f'box(x,{z},z,7,{z}-h-24,7,0xb65a6a);escort_pink(x,z,h,38+(i&1)*7);'
  assert original.count(f)==num
  original=original.replace(f,'/* diagnostic: suppress pink bulb and stem only */')
 assert (off/'escort_scene.h').read_text()==original
print('PASS independent old/new bloom-only suppression')
def rgb(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def trace(d):return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith('ESCORTBLOOM ')]
def bench(d):return next(l for l in (d/'trace.log').read_text().splitlines() if l.startswith('PASS ESCORTBLOOM 600'))
def pink(im,mask=None):
 r,g,b=im.transpose(2,0,1);m=(r>145)&(r>g*1.6)&(b>r*.38)&(b>g*1.4)
 return m if mask is None else m&mask
def shapes(m,min_area=45):
 lab,n=label(m);out=[]
 for j,s in enumerate(find_objects(lab),1):
  if s is None:continue
  y,x=s;cnt=(lab[s]==j).sum()
  if cnt>min_area:out.append((int(cnt),(x.start,y.start,x.stop,y.stop),round((y.stop-y.start)/(x.stop-x.start),2)))
 return out
for tag in ['C1391','C1392','C1394','C1415','C1435','C1455']:
 print('SOURCE',tag,'pink components (area, bbox, aspect):',shapes(pink(rgb(a.source_frames/(tag+'.png')))))
print('SOURCE separate first C1391–1395, terrace C1415/C1430/C1435 and final C1455; latter clipped, motif/color only, no exact shared shape or placement asserted.')
for fmt in ('exe','cue'):
 roots=(a.baseline,a.capture_root,a.old_off,a.new_off);dirs=[p/f'escortbloom-{fmt}' for p in roots];b,c,oo,no=dirs
 rows=[trace(d) for d in dirs];assert len(rows[0])==22
 state=lambda rows:[s.rsplit(' polys ',1)[0] for s in rows]
 assert all(state(r)==state(rows[0]) for r in rows)
 assert bench(b)==bench(c)=='PASS ESCORTBLOOM 600 VBlanks updates 100 max polygons 1228 overflow 0'
 assert bench(oo)==bench(no)=='PASS ESCORTBLOOM 600 VBlanks updates 120 max polygons 1228 overflow 0'
 total=changed=0;fs=sorted(b.glob('*.ppm'));assert len(fs)==22
 for f in fs:
  x,y,h,k=[rgb(d/f.name) for d in dirs];assert np.array_equal(h,k),f
  diff=(x!=y).any(2);u=(x!=h).any(2)|(y!=k).any(2);assert not (diff&~u).any(),f
  total+=int(diff.sum());changed+=int(diff.any())
  for d,im in zip(roots,(x,y,h,k)):assert np.array_equal(im,rgb(d/f'escortbloom-{"cue" if fmt=="exe" else "exe"}'/f.name)),(d,f)
  if f.stem in ('escortbloom-first','escortbloom-entry','escortbloom-entry-close','escortbloom-stem','escortbloom-final-flowers'):
   print(f'PASS {fmt} {f.stem}: old pink shapes {shapes(pink(x,(x!=h).any(2)),10)} -> {shapes(pink(y,(y!=k).any(2)),10)}')
 print(f'PASS {fmt}: 22 matched controller views, {changed} changed; all {total:,} changed pixels confined to actual bloom support; bloom-off backgrounds and gameplay exact, actual 100/600 VBlank retained')
 for fmt2 in ('exe','cue'):
  if fmt!=fmt2:continue
  d=a.capture_root/f'escortfirstpacket-{fmt}';b2=a.baseline/f'escortfirstpacket-{fmt}'
  lines=lambda p,tag:[l.split() for l in (p/'trace.log').read_text().splitlines() if l.startswith(tag)]
  old=lines(b2,'PACKET ');new=lines(d,'PACKET ');assert len(old)==len(new)==256 and [r[:7] for r in old]==[r[:7] for r in new]
  assert all(int(r[-1])==0 for r in new)
  b0=rgb(b2/'escortpacket-first-bloom-008.ppm')[11:43,18:82];rr,gg,bb=b0.transpose(2,0,1);m=((rr>100)&(rr>gg*1.6)&(rr>bb*1.8))|((rr>100)&(gg>100)&(bb>110))
  fs=sorted(d.glob('*.ppm'));assert len(fs)==32
  for f in fs:assert ((rgb(f)[11:43,18:82]==b0).all(2)&m).sum()==m.sum(),f
  print(f'PASS {fmt}: additional 256 first-bloom camera updates, zero rejects, maximum {max(int(r[8]) for r in new)} of114688 bytes, all 32 HUD masks exact')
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
if a.baseline_full:
 paths=sorted(x for x in a.capture_root.glob('*.ppm') if not x.name.startswith('escort-') and (a.baseline_full/x.name).is_file());assert len(paths)>100
 diff=[x.name for x in paths if x.read_bytes()!=(a.baseline_full/x.name).read_bytes()];assert not diff,diff
 print(f'PASS {len(paths)} matching full-suite non-Area13 capture files byte-identical across old/new build')

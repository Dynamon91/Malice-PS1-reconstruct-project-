"""Observed late yellow shapes, provisional native placements and actual controls."""
from pathlib import Path
import argparse,hashlib,re
from PIL import Image
import numpy as np
from scipy.ndimage import label,find_objects
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v072/verify/src'))
p.add_argument('--source-frames',type=Path)
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--pre-order',nargs=2,type=Path)
a=p.parse_args()
root=Path(__file__).resolve().parents[1]
def rgb(p):return np.array(Image.open(p).convert('RGB')).astype(np.int32)
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
before,after=files(a.source_baseline),files(a.source_current)
assert set(before)==set(after) and {k for k in before if before[k]!=after[k]}=={'cat_scene.h','cat_pond.h'}
os=(a.source_baseline/'cat_scene.h').read_text();ns=(a.source_current/'cat_scene.h').read_text()
def sites(s):
 a=re.search(r'static const short cat_crystals\[.*?\]=\{(.*?)\};',s,re.S)
 return [tuple(map(int,m)) for m in re.findall(r'\{(-?\d+),(-?\d+)\}',a[1])]
o,n=sites(os),sites(ns)
assert len(o)==17 and n==o+[(-5780,6100),(-6200,6350),(-6500,6650)]
for x,z in n[17:]:
 assert ((x+5950)*256//1650)**2+((z-5950)*256//1450)**2<256**2
assert os[os.index('static void cat_collect'):os.index('/* Reject a ground block')].replace('i<17','i<CAT_CRYSTAL_COUNT')==ns[ns.index('static void cat_collect'):ns.index('/* Reject a ground block')]
assert os[os.index('static void cat_crystal_draw'):os.index('static void cat_star')]==ns[ns.index('static void cat_crystal_draw'):ns.index('/* Late floating crystals')]
assert os[os.index('static void cat_star'):os.index('static void cat_render')]==ns[ns.index('static void cat_star'):ns.index('static void cat_render')]
oldp=(a.source_baseline/'cat_pond.h').read_text();npd=(a.source_current/'cat_pond.h').read_text()
assert npd==oldp.replace(' int dx=camera_eye.x+5410,dz=camera_eye.z-5940;',''' int dx=camera_eye.x+5410,dz=camera_eye.z-5940;
 // An elevated, spatially separated aerial view exposed the underlying
 // leaf in the cap centre. Keep the established normal/standing cap
 // ordering; use a local nearer bucket only in the separated aerial view.
 int px=player.x+5410,pz=player.z-5940;
 int top_bias=(!grounded&&player.y<-108&&px*px+pz*pz>200*200)?-7:0;''').replace('pond_cap_bias=0;pond_cap_tri(p->center,p->rim[k],p->rim[j],top,ca,cb);','pond_cap_bias=top_bias;pond_cap_tri(p->center,p->rim[k],p->rim[j],top,ca,cb);')
print('PASS all prior 17 sites, physical pickup threshold, crystal/spark draw, all terrain/water/pad/cap support and textures unchanged; three estimated late sites only, isolated aerial ordering correction')
def yellow(f):
 r,g,b=f.transpose(2,0,1);return (r>100)&(g>75)&(g>r*.65)&(b<g*.65)&(r>1.3*b)
def components(f):
 m=yellow(f);m[:36,:90]=0;l,N=label(m);out=[]
 for i,sl in enumerate(find_objects(l),1):
  if sl is None:continue
  count=int((l[sl]==i).sum())
  if count>=14:
   y,x=sl;out.append((count,x.start,y.start,x.stop-1,y.stop-1))
 return sorted(out,reverse=True)
source_areas=[[261,208,61],[318,234,60],[320,234,68],[256,164,51],[269,116,37],[671,246,69]]
if a.source_frames:
 for sec,expected in zip(('445.5','446','446.5','447','447.5','448'),source_areas):
  im=np.array(Image.open(a.source_frames/f'C{sec}.png').convert('RGB').resize((320,240),Image.Resampling.LANCZOS)).astype(np.int32)
  assert [x[0] for x in components(im)[:3]]==expected
print('PASS six source frames 445.5–448 show three persistent large yellow components (not proof of exact pickup order/world transform)')
def bleed(f):
 r,g,b=f.transpose(2,0,1);m=(g>r*1.5)&(g>b*1.5)&(g>20);return int(m[176:200,100:130].sum())
def actor(f):
 r,g,b=f.transpose(2,0,1);return ((r>90)&(r>g*1.6)&(r>b*1.4))|((r>135)&(g>120)&(b>120)&(abs(r-g)<45)&(abs(r-b)<70))
for fmt in ('exe','cue'):
 for mode,nfiles,changed,expected in [('pondmodel',16,6,1211),('pondcap',12,9,3543),('pondedge',1,0,0)]:
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}';o=(b/'trace.log').read_text();n=(c/'trace.log').read_text()
  prefix={'pondmodel':'PONDMODEL ','pondcap':'PONDCAP ','pondedge':'PONDEDGE '}[mode]
  rec=lambda s:[x.rsplit(' polys ',1)[0] for x in s.splitlines() if x.startswith(prefix)]
  assert rec(o)==rec(n) and len(rec(n))==nfiles
  if mode!='pondedge':
   assert 'PASS C pond 600 VBlanks, updates 300 max polygons 886 overflow 0' in o
   assert 'PASS C pond 600 VBlanks, updates 300 max polygons 922 overflow 0' in n
  for pref in ('CAPRIM ','CAPSTEM ','PONDRIM ','PONDSHORE '):
   rows=lambda s:[x for x in s.splitlines() if x.startswith(pref)]
   assert rows(o)==rows(n)
  fs=sorted(c.glob(f'{mode}-*.ppm'));assert len(fs)==nfiles
  count=0;delta=0
  for f in fs:
   oldim,newim=rgb(b/f.name),rgb(f);m=(oldim!=newim).any(2)
   assert not (m&~(yellow(oldim)|yellow(newim))).any(),f
   assert np.array_equal(newim,rgb(a.capture_root/f'{mode}-{"cue" if fmt=="exe" else "exe"}'/f.name))
   count+=bool(m.any());delta+=int(m.sum())
  assert (count,delta)==(changed,expected),(fmt,mode,count,delta)
  print(f'PASS {fmt}: {mode} {nfiles} matched established views and controls, {delta} changed pixels confined to added yellow crystals; old actor/terrain/geometry exact otherwise')
 d=a.capture_root/f'pondgems-{fmt}';t=(d/'trace.log').read_text()
 lines=[s for s in t.splitlines() if s.startswith('PONDGEMS ')]
 assert lines==[
 'PONDGEMS start frame 10151 root -5423 -108 5954 mask 1ffe6 pickups 14 water 0 contacts 1 landings 3',
 'PONDGEMS leap frame 10166 root -5566 -234 6097 mask 1ffe6 pickups 14 water 0 contacts 1 landings 3',
 'PONDGEMS pickup 0 frame 10172 root -5588 -168 6097 mask 3ffe6 pickups 15 water 0 contacts 1 landings 3',
 'PONDGEMS pickup 1 frame 10258 root -6006 0 6361 mask 7ffe6 pickups 16 water 1 contacts 2 landings 4',
 'PONDGEMS pickup 2 frame 10336 root -6303 0 6658 mask fffe6 pickups 17 water 1 contacts 2 landings 4',
 'PONDGEMS revisit frame 10450 root -6303 0 6658 mask fffe6 pickups 17 water 1 contacts 2 landings 4']
 assert 'PASS C three late pond crystal contacts, no duplicate on revisit, reset all 20 sites' in t
 fs=sorted(d.glob('pondgems-*.ppm'));assert len(fs)==10
 for f in fs:assert np.array_equal(rgb(f),rgb(a.capture_root/f'pondgems-{"cue" if fmt=="exe" else "exe"}'/f.name))
 assert [r[0] for r in components(rgb(d/'pondgems-start.ppm'))]==[187,133,102]
 assert not components(rgb(d/'pondgems-return.ppm'))
 assert bleed(rgb(d/'pondgems-pickup-0.ppm'))==0
 if a.pre_order:
  for p,name,cnt in [(a.pre_order[0],'pickup-0',76),(a.pre_order[1],'leap',60)]:
   o,n=rgb(p),rgb(d/f'pondgems-{name}.ppm');m=(o!=n).any(2)
   assert int(m.sum())==cnt and not (m&actor(o)).any()
  assert bleed(rgb(a.pre_order[0]))==76
 print(f'PASS {fmt}: three visible gems then actual diagonal leap, one airborne and two wet pickups, exact increment +3 (14->17), revisit no duplicate, reset; all 10 new native captures identical across formats')
 print(f'PASS {fmt}: reproduced airborne cap green bleed 76->0 selected pixels; prior aerial actor foreground untouched; standing cap geometry/pose exact')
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
 for s in ('PASS C witch 600 VBlanks, updates 300 max polygons 1274 overflow 0','PASS C daylight 600 VBlanks updates 150 max polygons 1437 overflow 0','bird approach move: 232 VBlanks, 45 simulation updates, x1485 z5583 y-310','PASS C pond 600 VBlanks, updates 300 max polygons 922 overflow 0'):
  assert s in log
 print(f'PASS {fmt}: 240 controls, all benchmark update thresholds unchanged, zero overflows')

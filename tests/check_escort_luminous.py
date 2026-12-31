"""Actual native luminous shield/forked form reconstruction, isolated render proof."""
from pathlib import Path
import argparse,hashlib
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','old_off','new_off'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v088/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,default=Path('release/v089/luminous-prep/original-psx_harness.c'))
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--source-frames',type=Path,default=Path('build/v089-luminous-ref'))
p.add_argument('--packet-baseline',type=Path,default=Path('release/v088/green-prep/candidate/build'))
p.add_argument('--baseline-full',type=Path)
p.add_argument('--skip-full',action='store_true')
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(old)==set(new) and {k for k in old if old[k]!=new[k]}=={'escort_scene.h'}
def split(s):
 i=s.index('// C1445–1447:');j=s.index('static void escort_last_cap(',i)
 return s[:i],s[i:j],s[j:]
s=(a.source_baseline/'escort_scene.h').read_text();n=(a.source_current/'escort_scene.h').read_text()
o,v=split(s),split(n)
assert o[0]==v[0] and o[2]==v[2] and o[1]!=v[1]
assert 'int x=160,z=7350,base=-290,y=base-30;' in v[1] and 'if(!coarse_visible(x,z,330))return;' in v[1]
print('PASS only the luminous form draw and helper geometry change; root and culling exact, all gameplay, materials, other actors, collision and path unchanged')
h=a.old_harness.read_text();q=a.new_harness.read_text();start=' if(argc>4&&!strcmp(argv[4],"escortluminous")){';end=' if(argc>4&&!strcmp(argv[4],"menuatlas")){'
assert q.count(start)==1 and q[:q.index(start)]==h[:h.index(end)] and q[q.index(end):]==h[h.index(end):]
print('PASS optional controller mode only; old 240 and packet route statements exact')
for base,original,off in [(a.source_baseline,s,a.old_off.parent/'src'),(a.source_current,n,a.new_off.parent/'src')]:
 b=files(base);m=files(off);assert set(b)==set(m) and {k for k in b if b[k]!=m[k]}=={'escort_scene.h'}
 f='static void escort_luminous_form(void){'
 assert (off/'escort_scene.h').read_text()==original.replace(f,f+'\n return; /* diagnostic: suppress only luminous angular form */')
print('PASS actual independent old/new form-off diagnostic source deltas')
def rgb(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def lower(mask):
 y,x=np.where(mask);y0,y1=y.min(),y.max();t=y0+.45*(y1-y0+1)
 return int((mask&(np.arange(len(mask))[:,None]>=t)).sum()),int(mask.sum())
for name,box,want in [('C1445.00',(285,0,420,145),(2096,3733)),('C1445.75',(270,0,465,202),(5548,9406)),('C1446.00',(275,0,525,245),(9406,16335)),('C1446.25',(185,0,560,270),(16981,28271))]:
 im=rgb(a.source_frames/(name+'.png'));x0,y0,x1,y1=box;im=im[y0:y1,x0:x1]
 r,g,b=im.transpose(2,0,1);m=(g>r*1.3)&(g>b*1.12)&(g>145)
 assert lower(m)==want
print('SOURCE later C1445–1446.25: visible bright green lower leaf-like shield dominates roughly 56–60% of selected green support below normalized 45% height, long upper forked prongs and blue braces observed; masks differ from native on/off support and are not an accuracy percent or evidence of species/identity')
def trace(d):return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith('ESCORTLUMINOUS ')]
def bench(d):return next(l for l in (d/'trace.log').read_text().splitlines() if l.startswith('PASS ESCORTLUMINOUS 600'))
for fmt in ('exe','cue'):
 roots=(a.baseline,a.capture_root,a.old_off,a.new_off);dirs=[p/f'escortluminous-{fmt}' for p in roots];b,c,oo,no=dirs
 rows=[trace(d) for d in dirs];assert len(rows[0])==16
 state=lambda rows:[s.rsplit(' polys ',1)[0] for s in rows]
 assert all(state(r)==state(rows[0]) for r in rows)
 assert bench(b)=='PASS ESCORTLUMINOUS 600 VBlanks updates 100 max polygons 1805 overflow 0'
 assert bench(c)=='PASS ESCORTLUMINOUS 600 VBlanks updates 100 max polygons 1919 overflow 0'
 assert bench(oo)==bench(no)=='PASS ESCORTLUMINOUS 600 VBlanks updates 100 max polygons 1767 overflow 0'
 total=changed=0;fs=sorted(b.glob('*.ppm'));assert len(fs)==16
 for f in fs:
  x,y,h,k=[rgb(d/f.name) for d in dirs];assert np.array_equal(h,k)
  diff=(x!=y).any(2);u=(x!=h).any(2)|(y!=k).any(2);assert not (diff&~u).any()
  total+=int(diff.sum());changed+=int(diff.any())
  for d,im in zip(roots,(x,y,h,k)):assert np.array_equal(im,rgb(d/f'escortluminous-{"cue" if fmt=="exe" else "exe"}'/f.name))
 assert total==43439 and changed==15
 print(f'PASS {fmt}: 16 matched controller views, 15 changed; all 43,439 changed image pixels confined to actual luminous form support; form-off backgrounds exact and gameplay exact')
 for tag,want in [('approach-2',((525,1184),(921,1484))),('orbit-0',((886,1674),(1115,1826))),('orbit-3',((1519,2668),(2464,3681)))]:
  f=f'escortluminous-{tag}.ppm';x,y,h,k=[rgb(d/f) for d in dirs];z=(lower((x!=h).any(2)),lower((y!=k).any(2)))
  assert z==want,(tag,z)
  print(f'PASS {fmt} {tag}: local lower visible actor support {z[0][0]}/{z[0][1]} -> {z[1][0]}/{z[1][1]} pixels, broad lower leaf silhouette; not overall fidelity')
 print(f'PASS {fmt}: actual 100/600 VBlank update budget retained, maximum1805->1919 polygons, zero overflow')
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

"""Actual native C835–850 early ochre floor with organic shadows proof."""
from pathlib import Path
import argparse,hashlib,re,subprocess,tempfile,shutil
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','old_off','new_off'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v096/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,default=Path('release/v096/indexed-prep/candidate/tests/psx_harness.c'))
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--source-frames',type=Path,default=Path('build/v095-sand-ref'))
p.add_argument('--packet-baseline',type=Path,default=Path('release/v096/indexed-prep/candidate/build'))
p.add_argument('--baseline-full',type=Path)
p.add_argument('--old-makefile',type=Path,default=Path('release/v096/verify/Makefile'))
p.add_argument('--new-makefile',type=Path,default=Path('Makefile'))
p.add_argument('--generators',type=Path,default=Path('tools'))
p.add_argument('--skip-full',action='store_true')
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(new)-set(old)=={'sand_early_light.h'} and set(old)<=set(new) and {k for k in old if old[k]!=new[k]}=={'sand_scene.h','sand_textures.h'}
s=(a.source_baseline/'sand_scene.h').read_text();n=(a.source_current/'sand_scene.h').read_text()
s=s.replace('#include "sand_late_textures.h"','#include "sand_late_textures.h"\n#include "sand_early_light.h"')
i=s.index('static void sand_render(void){');j=s.index(' // Solid ramp,',i)
k=n.index('// Local static shadow field,');l=n.index(' // Solid ramp,',k)
assert s[:i]==n[:k] and s[j:]==n[l:]
# Preserve all original route geometry and per-tile visibility statements.
for f in ('int zz=clamp(z+160,-220,2560);if(z<400&&zz>400)zz=400;if(z<1520&&zz>1520)zz=1520;',
 'if(z<400&&(x< -480||xx>480))continue;if(z>=1520&&x>=-125&&xx<=125)continue;',
 'if(!coarse_visible((x+xx)/2,(z+zz)/2,150))continue;',
 'int h=z<400?(400-z)/3:0,hh=zz<400?(400-zz)/3:0;'):
 assert f in n[k:l],f
assert 'sand_early_tint[zi][i]' in n[k:l]
assert a.new_makefile.read_text()==a.old_makefile.read_text().replace('src/sand_late_textures.h src/fire_scene.h','src/sand_late_textures.h src/sand_early_light.h src/fire_scene.h')
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
print('PASS only the early floor material, static vertex colors and UVs change; actual walk geometry, collision and other scene/route statements exact')
def decode(p):
 s=p.read_text();pal,ix=s.split('sand_tex_indices',1)
 p=[int(w,16) for w in re.findall(r'0x[0-9a-f]{4}',pal)];ind=[int(w,16) for w in re.findall(r'0x[0-9a-f]{2}',ix)];assert len(ind)==8192 and len(p)<=256
 return np.array([p[x] for x in ind],dtype=np.uint16).reshape(64,128)
o=decode(a.source_baseline/'sand_textures.h');v=decode(a.source_current/'sand_textures.h')
assert np.array_equal(o[:,32:],v[:,32:]) and np.all(v[:,0:32]>0) and np.all(v[:,0:32]<0x8000)
print('PASS exact material words for moss/rock/ramp unchanged; only opaque ochre tile changes')
with tempfile.TemporaryDirectory() as d:
 d=Path(d);(d/'src').mkdir()
 for name in ('make_sand_atlas.py','make_sand_early_light.py','pack_indexed.py'):shutil.copy(a.generators/name,d/name)
 for name,f in [('make_sand_atlas.py','sand_textures.h'),('make_sand_early_light.py','sand_early_light.h')]:
  subprocess.run(['python',str(d/name)],cwd=d,check=True)
  assert (d/'src'/f).read_bytes()==(a.source_current/f).read_bytes()
print('PASS reproducible native indexed ground atlas and static vertex light field')
for base,original,off in [(a.source_baseline,(a.source_baseline/'sand_scene.h').read_text(),a.old_off.parent/'src'),(a.source_current,(a.source_current/'sand_scene.h').read_text(),a.new_off.parent/'src')]:
 b=files(base);m=files(off);assert set(b)==set(m) and {k for k in b if b[k]!=m[k]}=={'sand_scene.h'}
 i=original.index(' // Grid strips use exact walk surface heights.');j=original.index(' // Solid ramp,',i)
 assert (off/'sand_scene.h').read_text()==original[:i]+' /* diagnostic: suppress early sand floor only */\n'+original[j:]
print('PASS independent old/new early floor-off source deltas')
def rgb(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
crops=[('C835',(300,215,530,350)),('C842',(350,205,520,340)),('C850',(135,180,300,330))]
z=np.concatenate([rgb(a.source_frames/(f+'.png'))[y:y1,x:x1].reshape(-1,3) for f,(x,y,x1,y1) in crops]);quant=[10,25,50,75,90];tar=np.percentile(z,quant,axis=0).round().astype(int)
assert tar.tolist()==[[20,22,0],[48,33,0],[111,59,0],[118,62,0],[122,66,2]]
print('SOURCE later C835/C842 bright ochre and C850 broad rock shadow; selected local aggregate quantiles',tar.tolist(),'approximate source motif, not overall fidelity')
def trace(d):return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith('SANDPLANT ')]
def bench(d):return next(l for l in (d/'trace.log').read_text().splitlines() if l.startswith('PASS SANDPLANT 600'))
def lines(p,tag):return [l.split() for l in (p/'trace.log').read_text().splitlines() if l.startswith(tag)]
for fmt in ('exe','cue'):
 roots=(a.baseline,a.capture_root,a.old_off,a.new_off);dirs=[p/f'sandplant-{fmt}' for p in roots];b,c,oo,no=dirs
 rows=[trace(d) for d in dirs];state=lambda rows:[s.rsplit(' polys ',1)[0] for s in rows]
 assert all(state(r)==state(rows[0]) for r in rows)
 for d in dirs:assert 'updates 120' in bench(d) and 'overflow 0' in bench(d),bench(d)
 print('PASS',fmt,'benchmark',bench(b),'=>',bench(c))
 total=changed=0;fs=sorted(b.glob('*.ppm'));assert len(fs)==len(rows[0]) and len(fs)==23;scores=[]
 for f in fs:
  x,y,h,k=[rgb(d/f.name) for d in dirs];assert np.array_equal(h,k),f
  diff=(x!=y).any(2);u=(x!=h).any(2)|(y!=k).any(2);assert not (diff&~u).any(),f
  total+=int(diff.sum());changed+=int(diff.any())
  for d,im in zip(roots,(x,y,h,k)):assert np.array_equal(im,rgb(d/f'sandplant-{"cue" if fmt=="exe" else "exe"}'/f.name)),(d,f)
  if f.stem in ('sandplant-clearing','sandplant-ramp','sandplant-approach','sandplant-orbit-0-4','sandplant-orbit-0-6'):
   qq=[np.percentile(im[(im!=off).any(2)],quant,axis=0).round().astype(int) for im,off in ((x,h),(y,k))]
   score=[int(np.abs(t-tar).sum()) for t in qq];scores.append(score)
   print(f'PASS {fmt} {f.stem}: local RGB quantile distance {score[0]} -> {score[1]}')
 ss=np.array(scores)
 assert ss[:,1].sum()<ss[:,0].sum()
 print(f'PASS {fmt}: aggregate selected local palette {ss[:,0].sum()} -> {ss[:,1].sum()}, {(ss[:,1]<ss[:,0]).sum()}/{len(ss)} improve')
 print(f'PASS {fmt}: {len(fs)} matched controller views, {changed} changed; all {total:,} changes confined to actual early floor support; floor-off backgrounds and gameplay exact')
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

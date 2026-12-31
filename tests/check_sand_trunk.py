"""Actual native C835 blue bark and dark green late trees proof."""
from pathlib import Path
import argparse,hashlib,re,subprocess,tempfile,shutil
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','old_off','new_off'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v098/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,default=Path('release/v098/sandrock-prep/culled/tests/psx_harness.c'))
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--old-makefile',type=Path,default=Path('release/v098/verify/Makefile'))
p.add_argument('--new-makefile',type=Path,default=Path('Makefile'))
p.add_argument('--generators',type=Path,default=Path('tools'))
p.add_argument('--packet-baseline',type=Path,default=Path('release/v098/sandrock-prep/culled/build'))
p.add_argument('--baseline-full',type=Path)
p.add_argument('--skip-full',action='store_true')
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(new)-set(old)=={'sand_trunk_texture.h'} and set(old)<=set(new) and {k for k in old if old[k]!=new[k]}=={'sand_scene.h'}
s=(a.source_baseline/'sand_scene.h').read_text();n=(a.source_current/'sand_scene.h').read_text()
s=s.replace('#include "sand_rock_texture.h"','#include "sand_rock_texture.h"\n#include "sand_trunk_texture.h"')
s=s.replace(' day_alice_load();day_combat_load();sand_reset();',' RECT bark={864,384,64,64};dialog_upload_indexed(&bark,(IndexedTexture)INDEXED_TEXTURE(sand_trunk_tex));\n day_alice_load();day_combat_load();sand_reset();')
i=s.index('static void sand_trunk(');j=s.index('// Local native Gouraud plant',i)
k=n.index('// C835: flared angular blue base,');l=n.index('// Local native Gouraud plant',k)
assert s[:i]==n[:k] and s[j:]==n[l:]
assert a.new_makefile.read_text()==a.old_makefile.read_text().replace('src/sand_rock_texture.h src/fire_scene.h','src/sand_rock_texture.h src/sand_trunk_texture.h src/fire_scene.h')
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
print('PASS only native trunk geometry, supplementary atlas upload and dependency change; collision and all routes exact')
with tempfile.TemporaryDirectory() as d:
 d=Path(d);(d/'src').mkdir();(d/'build').mkdir()
 for name in ('make_sand_trunk_atlas.py','pack_indexed.py'):shutil.copy(a.generators/name,d/name)
 subprocess.run(['python',str(d/'make_sand_trunk_atlas.py')],cwd=d,check=True)
 assert (d/'src/sand_trunk_texture.h').read_bytes()==(a.source_current/'sand_trunk_texture.h').read_bytes()
print('PASS reproducible independent RGB555 indexed cool bark atlas')
for base,off in [(a.source_baseline,a.old_off.parent/'src'),(a.source_current,a.new_off.parent/'src')]:
 b=files(base);m=files(off);assert set(b)==set(m) and {k for k in b if b[k]!=m[k]}=={'sand_scene.h'}
 s=(base/'sand_scene.h').read_text()
 assert (off/'sand_scene.h').read_text()==s.replace('static void sand_trunk(int x,int z,int r,int height){','static void sand_trunk(int x,int z,int r,int height){\n return; /* diagnostic: suppress trunks only */')
print('PASS independent old/new trunk-off source deltas')
def rgb(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def lines(p,tag):return [l.split() for l in (p/'trace.log').read_text().splitlines() if l.startswith(tag)]
def hud(ref):
 r=rgb(ref)[11:43,18:82];rr,gg,bb=r.transpose(2,0,1);m=((rr>100)&(rr>gg*1.6)&(rr>bb*1.8))|((rr>100)&(gg>100)&(bb>110));assert int(m.sum())==615
 return r,m
for fmt in ('exe','cue'):
 r,m=hud(a.baseline/f'sandrock-{fmt}'/'sandrock-top.ppm')
 for mode,nview,rate in [('sandrock',21,150),('sandrocklate',12,120)]:
  tag=mode.upper();roots=(a.baseline,a.capture_root,a.old_off,a.new_off);dirs=[d/f'{mode}-{fmt}' for d in roots];b,c,o,n=dirs
  rows=[[l.rsplit(' polys ',1)[0] for l in (d/'trace.log').read_text().splitlines() if l.startswith(tag+' ')] for d in dirs]
  assert all(q==rows[0] for q in rows) and len(rows[0])==nview
  bench=[next(l for l in (d/'trace.log').read_text().splitlines() if l.startswith('PASS '+tag+' 600')) for d in dirs]
  assert all(f'updates {rate}' in t for t in bench[:2]) and all('overflow 0' in t for t in bench)
  print('PASS',fmt,mode,bench[0],'=>',bench[1])
  total=changed=0
  fs=sorted(b.glob('*.ppm'));assert len(fs)==nview
  for f in fs:
   x,y,h,k=[rgb(d/f.name) for d in dirs];assert np.array_equal(h,k),f
   dif=(x!=y).any(2);u=(x!=h).any(2)|(y!=k).any(2);assert not (dif&~u).any(),f
   total+=int(dif.sum());changed+=int(dif.any())
   for root,im in zip(roots,(x,y,h,k)):assert np.array_equal(im,rgb(root/f'{mode}-{"cue" if fmt=="exe" else "exe"}'/f.name)),(root,f)
  assert changed>0 and total>0
  print(f'PASS {fmt} {mode}: {nview} matched native views, {changed} changed, all {total:,} changes confined to actual trunk support, trunk-off backgrounds and gameplay exact')
  fs=sorted(c.glob(f'{mode}-orbit-*.ppm'));assert len(fs)==(16 if mode=='sandrock' else 8)
  for f in fs:assert ((rgb(f)[11:43,18:82]==r).all(2)&m).sum()==615,f
  print(f'PASS {fmt} {mode}: {len(fs)} sampled orbit HUD masks exact')
  if mode=='sandrock':
   old=lines(b,'SANDROCKPACKET ');new=lines(c,'SANDROCKPACKET ');assert len(old)==len(new)==256 and [q[:5] for q in old]==[q[:5] for q in new] and all(int(q[-1])==0 for q in new)
   print(f'PASS {fmt}: 256 normal/close Area7 orbit updates, zero rejects, peak {max(int(q[6]) for q in new)} of114688')
 if not a.skip_full:
  log=(a.capture_root/f'test-{fmt}.log').read_text();assert sum(l.startswith('PASS') for l in log.splitlines())==240
  for key in ('PASS C jump lands on rock and contacts second route gold object','PASS C local boundary, no invented next map or forced crash'):assert key in log
  # The earlier plant camera route remains valid, with expected visual changes to rocks.
  d=a.capture_root/f'sandplant-{fmt}';b=a.packet_baseline/f'sandplant-{fmt}'
  assert 'updates 120' in next(l for l in (d/'trace.log').read_text().splitlines() if l.startswith('PASS SANDPLANT 600'))
  old=lines(b,'SANDPACKET ');new=lines(d,'SANDPACKET ');assert len(old)==len(new)==256 and [q[:5] for q in old]==[q[:5] for q in new] and all(int(q[-1])==0 for q in new)
  fs=sorted(d.glob('sandplant-orbit-*.ppm'));assert len(fs)==16
  for f in fs:assert ((rgb(f)[11:43,18:82]==r).all(2)&m).sum()==615
  print(f'PASS {fmt}: previous plant 256 orbit updates, zero drops and 16 HUD masks')
  for mode,count,nframes in [('escortpacket',352,2816),('escortfirstpacket',32,256)]:
   d=a.capture_root/f'{mode}-{fmt}';b=a.packet_baseline/f'{mode}-{fmt}'
   old=lines(b,'PACKET ');new=lines(d,'PACKET ');assert len(old)==len(new)==nframes and old==new and all(int(q[-1])==0 for q in new)
   r,m=hud(a.packet_baseline/f'escortpacket-{fmt}'/'escortpacket-interior-center-008.ppm')
   fs=sorted(d.glob('*.ppm'));assert len(fs)==count
   for f in fs:assert ((rgb(f)[11:43,18:82]==r).all(2)&m).sum()==615
   print(f'PASS {fmt}: {mode} {nframes} exact counter updates, zero rejects, {count} HUD masks')
if a.baseline_full:
 paths=sorted(x for x in a.capture_root.glob('*.ppm') if not x.name.startswith('sand-') and (a.baseline_full/x.name).is_file());assert len(paths)>100
 diff=[x.name for x in paths if x.read_bytes()!=(a.baseline_full/x.name).read_bytes()];assert not diff,diff
 print(f'PASS {len(paths)} matching full-suite non-Area7 captures byte-identical across old/new build')

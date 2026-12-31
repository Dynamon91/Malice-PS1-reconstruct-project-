"""Actual native C898/C914/C926 late ochre shadow and yellow lamp field."""
from pathlib import Path
import argparse,hashlib,re,subprocess,tempfile,shutil
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','old_off','new_off'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v099/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,default=Path('release/v099/sandtrunk-prep/compact/tests/psx_harness.c'))
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--old-makefile',type=Path,default=Path('release/v099/verify/Makefile'))
p.add_argument('--new-makefile',type=Path,default=Path('Makefile'))
p.add_argument('--generators',type=Path,default=Path('tools'))
p.add_argument('--packet-baseline',type=Path,default=Path('release/v099/sandtrunk-prep/compact/build'))
p.add_argument('--baseline-full',type=Path)
p.add_argument('--skip-full',action='store_true')
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(new)-set(old)=={'sand_late_light.h'} and set(old)<=set(new) and {k for k in old if old[k]!=new[k]}=={'sand_scene.h','sand_late_textures.h'}
s=(a.source_baseline/'sand_scene.h').read_text();n=(a.source_current/'sand_scene.h').read_text()
s=s.replace('#include "sand_trunk_texture.h"','#include "sand_trunk_texture.h"\n#include "sand_late_light.h"')
i=s.index('static int sand_light(');j=s.index(' texture_tint=0;texture_shade=128;',i)
k=n.index('// Use the same native flat/Gouraud');l=n.index(' texture_tint=0;texture_shade=128;',k)
assert s[:i]==n[:k] and s[j:]==n[l:]
for x in ('if(z<3220&&zz>3220)zz=3220;if(z<3800&&zz>3800)zz=3800;if(z<4850&&zz>4850)zz=4850;if(z<4960&&zz>4960)zz=4960;if(z<5000&&zz>5000)zz=5000;', 'static const short e[]={-940,-690,-500,-300,-145,-125,0,125,145,300,500,680,940};','if(z<3220&&x>=-125&&xx<=125)continue;', 'if(z>=3800&&z<=4850&&xx<=-690)continue;', 'if(z>=5000&&(x< -145||xx>145))continue;', 'if(z>=4960&&x>=-145&&xx<=145)continue;', 'if(!coarse_visible((x+xx)/2,(z+zz)/2,150))continue;', 'Pos a={x,0,z},b={xx,0,z},c={x,0,zz},d={xx,0,zz};'):
 assert x in s[i:j] and x in n[k:l],x
assert a.new_makefile.read_text()==a.old_makefile.read_text().replace('src/sand_trunk_texture.h src/fire_scene.h','src/sand_trunk_texture.h src/sand_late_light.h src/fire_scene.h')
h=a.new_harness.read_text();i=h.index(' if(argc>4&&!strcmp(argv[4],"sandlight"))');j=h.index(' if(argc>4&&!strcmp(argv[4],"menuatlas"))',i)
assert h[:i]+h[j:]==a.old_harness.read_text()
print('PASS only late floor UV/material/light interpolation, dependency and optional controller route change; geometry, collision and all other scene code exact')
def decode(p):
 s=p.read_text();pal,ix=s.split('sand_late_tex_indices',1)
 p=[int(w,16) for w in re.findall(r'0x[0-9a-f]{4}',pal)];ind=[int(w,16) for w in re.findall(r'0x[0-9a-f]{2}',ix)];assert len(ind)==8192 and len(p)<=256
 return np.array([p[x] for x in ind],dtype=np.uint16).reshape(64,128)
o=decode(a.source_baseline/'sand_late_textures.h');v=decode(a.source_current/'sand_late_textures.h')
assert np.array_equal(o[:,32:],v[:,32:]) and np.all(v[:,0:32]>0) and np.all(v[:,0:32]<0x8000)
print('PASS only opaque late ochre tile words differ, moss/pale wall/purple cap exact')
with tempfile.TemporaryDirectory() as d:
 d=Path(d);(d/'src').mkdir();(d/'build').mkdir()
 for name in ('make_sand_late_atlas.py','make_sand_late_light.py','pack_indexed.py'):shutil.copy(a.generators/name,d/name)
 for name,f in [('make_sand_late_atlas.py','sand_late_textures.h'),('make_sand_late_light.py','sand_late_light.h')]:
  subprocess.run(['python',str(d/name)],cwd=d,check=True)
  assert (d/'src'/f).read_bytes()==(a.source_current/f).read_bytes()
print('PASS reproducible independent RGB555 late atlas and static vertex light field')
for base,off in [(a.source_baseline,a.old_off.parent/'src'),(a.source_current,a.new_off.parent/'src')]:
 b=files(base);m=files(off);assert set(b)==set(m) and {k for k in b if b[k]!=m[k]}=={'sand_scene.h'}
 s=(base/'sand_scene.h').read_text();i=s.index(' for(int z=2560',s.index('static void sand_late_world('));j=s.index(' texture_tint=0;texture_shade=128;',i)
 assert (off/'sand_scene.h').read_text()==s[:i]+' /* diagnostic: suppress late sand floor only */\n'+s[j:]
print('PASS independent old/new late floor-off source deltas')
def rgb(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def lines(p,tag):return [l.split() for l in (p/'trace.log').read_text().splitlines() if l.startswith(tag)]
def hud(ref):
 r=rgb(ref)[11:43,18:82];rr,gg,bb=r.transpose(2,0,1);m=((rr>100)&(rr>gg*1.6)&(rr>bb*1.8))|((rr>100)&(gg>100)&(bb>110));assert int(m.sum())==615
 return r,m
for fmt in ('exe','cue'):
 r,m=hud(a.packet_baseline/f'sandrock-{fmt}'/'sandrock-top.ppm')
 roots=(a.baseline,a.capture_root,a.old_off,a.new_off);dirs=[d/f'sandlight-{fmt}' for d in roots];b,c,o,n=dirs
 rows=[[l.rsplit(' polys ',1)[0] for l in (d/'trace.log').read_text().splitlines() if l.startswith('SANDLIGHT ')] for d in dirs]
 assert all(q==rows[0] for q in rows) and len(rows[0])==25
 bench=[next(l for l in (d/'trace.log').read_text().splitlines() if l.startswith('PASS SANDLIGHT 600')) for d in dirs]
 assert all('updates 150' in t and 'overflow 0' in t for t in bench)
 print('PASS',fmt,bench[0],'=>',bench[1])
 total=changed=0
 fs=sorted(b.glob('*.ppm'));assert len(fs)==25
 for f in fs:
  x,y,h,k=[rgb(d/f.name) for d in dirs];assert np.array_equal(h,k),f
  dif=(x!=y).any(2);u=(x!=h).any(2)|(y!=k).any(2);assert not (dif&~u).any(),f
  total+=int(dif.sum());changed+=int(dif.any())
  for root,im in zip(roots,(x,y,h,k)):assert np.array_equal(im,rgb(root/f'sandlight-{"cue" if fmt=="exe" else "exe"}'/f.name)),(root,f)
  if f.stem in ('sandlight-lamp','sandlight-lamp-close','sandlight-orbit-0-3','sandlight-orbit-0-6'):
   def bright(im,off):
    rr,gg,bb=im.transpose(2,0,1);return int(((im!=off).any(2)&(rr>=200)&(gg>=150)&(bb<=35)).sum())
   oldb,newb=bright(x,h),bright(y,k);assert newb>oldb
   print(f'PASS {fmt} {f.stem}: matched native bright warm floor pixels {oldb} -> {newb} (not comparable source pixel count)')
 print(f'PASS {fmt}: 25 actual matched views, {changed} changed, all {total:,} changes confined to late floor support, floor-off backgrounds and gameplay exact')
 fs=sorted(c.glob('sandlight-orbit-*.ppm'));assert len(fs)==16
 for f in fs:assert ((rgb(f)[11:43,18:82]==r).all(2)&m).sum()==615,f
 old=lines(b,'SANDLIGHTPACKET ');new=lines(c,'SANDLIGHTPACKET ');assert len(old)==len(new)==256 and [q[:5] for q in old]==[q[:5] for q in new] and all(int(q[-1])==0 for q in new)
 print(f'PASS {fmt}: 256 normal/close lamp orbit updates, zero rejects, peak {max(int(q[6]) for q in new)} of114688 and all16 HUDs exact')
 # Separate earlier rock routes retained, later route faster after static light interpolation.
 for mode,tag,rate in [('sandrock','SANDROCK',150),('sandrocklate','SANDROCKLATE',150),('sandplant','SANDPLANT',120)]:
  d=a.capture_root/f'{mode}-{fmt}';b=a.packet_baseline/f'{mode}-{fmt}'
  bench=next(l for l in (d/'trace.log').read_text().splitlines() if l.startswith('PASS '+tag+' 600'));assert f'updates {rate}' in bench and 'overflow 0' in bench
  before=next(l for l in (b/'trace.log').read_text().splitlines() if l.startswith('PASS '+tag+' 600'))
  print(f'PASS {fmt} {mode}: {before} => {bench}')
  if mode!='sandrocklate':
   label='SANDROCKPACKET ' if mode=='sandrock' else 'SANDPACKET '
   old=lines(b,label);new=lines(d,label);assert len(old)==len(new)==256 and [q[:5] for q in old]==[q[:5] for q in new] and all(int(q[-1])==0 for q in new)
  fs=sorted(d.glob(f'{mode}-orbit-*.ppm'));assert len(fs)==(8 if mode=='sandrocklate' else 16)
  for f in fs:assert ((rgb(f)[11:43,18:82]==r).all(2)&m).sum()==615,f
 if not a.skip_full:
  log=(a.capture_root/f'test-{fmt}.log').read_text();assert sum(l.startswith('PASS') for l in log.splitlines())==240
  for key in ('PASS C yellow light pool and white bulb reached without invented action','PASS C local boundary, no invented next map or forced crash'):assert key in log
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

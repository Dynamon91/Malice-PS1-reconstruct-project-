"""Independent celestial relief/corona: confined native pixels and actual phase proof."""
from pathlib import Path
import argparse,hashlib,re,struct,subprocess,tempfile,shutil
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','old_off','new_off'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v109/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,default=Path('release/v109/moon-celestial-prep/refined/tests/psx_harness.c'))
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--generators',type=Path,default=Path('tools'))
p.add_argument('--baseline-full',type=Path)
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(old)==set(new) and {k for k in old if old[k]!=new[k]}=={'moon_textures.h','moon_scene.h'}
s=(a.source_baseline/'moon_scene.h').read_text();n=(a.source_current/'moon_scene.h').read_text()
def outside_cloud(x):
 a=x.index(' int cloudshade=');b=x.index(' if(t>=280&&t<860)',a)
 return x[:a]+x[b:]
assert outside_cloud(s)==outside_cloud(n)
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
u=(a.source_baseline/'moon_textures.h').read_text();v=(a.source_current/'moon_textures.h').read_text()
def split(x):
 a=x.index('static const uint16_t moon_atlas_cloud_palette');b=x.index('static const uint16_t moon_atlas_celestial_rle',a)
 return x[:a],x[a:b],x[b:]
def decode(x):
 p,i=x.split('moon_atlas_cloud_indices',1)
 pal=[int(w,16) for w in re.findall(r'0x[0-9a-f]{4}',p)]
 ind=[int(w,16) for w in re.findall(r'0x[0-9a-f]{2}',i)]
 assert len(pal)<=256 and len(ind)==8192
 return np.array([pal[k] for k in ind],dtype=np.uint16).reshape(64,128)
a0,b0,c0=split(u);a1,b1,c1=split(v)
assert a0==a1 and c0==c1
assert np.array_equal(decode(b0)[:,:64],decode(b1)[:,:64])
assert not np.array_equal(decode(b0)[:,64:],decode(b1)[:,64:])
print('PASS only exact cloud tile and sprite positioning/tint change; floor, wall, celestial atlas words, timing, controls, geometry and harness unchanged')
with tempfile.TemporaryDirectory() as d:
 d=Path(d);(d/'src').mkdir();(d/'build').mkdir()
 for name in ['make_moon_textures.py','pack_indexed.py','pack_texture.py']:shutil.copy(a.generators/name,d/name)
 subprocess.run(['python',str(d/'make_moon_textures.py')],cwd=d,check=True)
 assert (d/'src/moon_textures.h').read_bytes()==(a.source_current/'moon_textures.h').read_bytes()
print('PASS independently reproducible atlas generator')
def image(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def lines(d,tag):return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith(tag)]
targets=[('clouds',(77,0,143,45),(45,0,111,45),[[0,2,8],[1,10,20],[6,22,37],[24,53,68]]),('clouds',(0,150,76,210),(0,150,76,210),[[0,3,9],[2,18,31],[22,45,48],[37,52,66]]),('separated',(5,130,94,200),(5,130,94,200),[[12,35,46],[26,52,55],[48,82,95],[73,111,124]]),('separated',(225,183,314,239),(225,183,314,239),[[6,24,37],[31,66,79],[47,81,97],[59,96,111]]),('aligned',(0,192,87,239),(0,192,87,239),[[0,4,8],[2,20,33],[15,40,53],[30,54,66]])]
def quant(f,c):
 x,y,z,w=c
 return np.quantile(image(f)[y:w,x:z].reshape(-1,3),[.25,.5,.75,.9],axis=0).astype(int)
def exact_frames(b,c,pattern='*.ppm'):
 fs=sorted(b.glob(pattern));assert fs
 assert {f.name for f in fs}=={f.name for f in c.glob(pattern)}
 for f in fs:assert (c/f.name).read_bytes()==f.read_bytes(),f
 return len(fs)
for fmt in ('exe','cue'):
 b=a.baseline/f'moonload-{fmt}';c=a.capture_root/f'moonload-{fmt}';o=a.old_off/f'moonload-{fmt}';n=a.new_off/f'moonload-{fmt}'
 assert lines(b,'MOONLOAD ')==lines(c,'MOONLOAD ') and len(lines(c,'MOONLOAD '))==3
 assert lines(b,'MOONPHASE ')==lines(c,'MOONPHASE ') and len(lines(c,'MOONPHASE '))==6
 changed=0;pixels=0
 for f in sorted(b.glob('*.ppm')):
  x=image(f);y=image(c/f.name);u=image(o/f.name);v=image(n/f.name)
  assert np.array_equal(u,v),f
  m=np.any(x!=y,axis=2);support=np.any(x!=u,axis=2)|np.any(y!=v,axis=2)
  assert not np.any(m&~support),f
  # HUD native opaque UV quad x18..81/y11..42.  The cold
  # framebuffer has a nonzero blue background, so explicitly remove
  # its uniform *off-build* clear color rather than treating it as HUD.
  region=u[11:43,18:82]; background=u[0,0]
  hud=np.any(region!=background,axis=2)
  assert np.array_equal(x[11:43,18:82][hud],y[11:43,18:82][hud]),f
  changed+=bool(m.any());pixels+=int(m.sum())
 assert changed==6 and len(list(b.glob('*.ppm')))==9
 print(f'PASS {fmt}: 9 actual transition/phase views, {changed} changed, all {pixels} changes confined to cloud sprite support; off backgrounds, HUD and phase ticks exact')
 u=v=improved=0
 for name,oldcrop,newcrop,q in targets:
  key=f'moonload-{name}.ppm';q=np.array(q);x=int(abs(quant(b/key,oldcrop)-q).sum());y=int(abs(quant(c/key,newcrop)-q).sum())
  improved+=y<x;(u:=u+x);(v:=v+y);print(f'PASS {fmt} {name} local motif palette {x} -> {y}')
 assert improved==4 and v<u
 print(f'PASS {fmt}: aggregate selected local palette {u} -> {v}, {improved}/5 improve; one early left crop worsens (not overall fidelity)')
 assert sum(l.startswith('PASS') for l in (a.capture_root/f'test-{fmt}.log').read_text().splitlines())==240
 for m,tag in [('escortpacket','PACKET '),('escortfirstpacket','PACKET '),('sandplant','SANDPACKET '),('sandrock','SANDROCKPACKET '),('sandrocklate','SANDROCKLATE '),('sandlight','SANDLIGHTPACKET '),('firecorridor','FIREPACKET '),('fireboundary','FIREBOUNDARY '),('fireleaf','FIRELEAFPACKET '),('fireoverhead','FIREOVERHEADPACKET ')]:
  b=a.baseline/f'{m}-{fmt}';c=a.capture_root/f'{m}-{fmt}'
  count=exact_frames(b,c);old=lines(b,tag);new=lines(c,tag);assert old==new
  print(f'PASS {fmt}: prior {m} {count} captures, {len(new)} exact trace records')
if a.baseline_full:
 paths=sorted(x for x in a.capture_root.glob('*.ppm') if (a.baseline_full/x.name).is_file());assert len(paths)>100
 diff=[x.name for x in paths if x.read_bytes()!=(a.baseline_full/x.name).read_bytes()]
 assert set(diff)=={'moon-clouds.ppm','moon-separated.ppm','moon-aligned.ppm'},diff
 print(f'PASS {len(paths)-len(diff)} matching unrelated full-suite captures byte-identical; only 3 eclipse views change')

"""Actual native 6/1/1 forest materials and cyan light pool."""
from pathlib import Path
import argparse,hashlib,re,tempfile,shutil,subprocess
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','route_baseline','old_off','new_off'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,required=True)
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,required=True)
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
b,n=files(a.source_baseline),files(a.source_current)
assert set(b)==set(n) and {k for k in b if b[k]!=n[k]}=={'wing_scene.h','wing_textures.h'}
s=(a.source_baseline/'wing_scene.h').read_text();t=(a.source_current/'wing_scene.h').read_text()
i=s.index('static unsigned wing_local_light(');j=s.index('/* Retain legacy depth order',i)
x=t.index('static unsigned wing_local_light(');y=t.index('/* Retain legacy depth order',x)
assert s[:i]==t[:x] and s[j:]==t[y:]
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
print('PASS only floor/bark tile colors and local RGB falloff change; geometry, packet path, rider/tether/HUD and all controls other scene code exact')
def atlas(p):
 s=p.read_text();i=s.index('static const uint16_t wing_atlas_tex');j=s.index('};',i)+2
 return np.array([int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',s[i:j])],dtype=np.uint16).reshape(128,128),s[j:]
o,old=atlas(a.source_baseline/'wing_textures.h');n,new=atlas(a.source_current/'wing_textures.h')
assert old==new and np.array_equal(o[64:],n[64:]) and np.any(o[:64,:64]!=n[:64,:64]) and np.any(o[:64,64:]!=n[:64,64:])
with tempfile.TemporaryDirectory() as d:
 d=Path(d);(d/'src').mkdir();(d/'build').mkdir()
 shutil.copy(a.source_baseline/'wing_textures.h',d/'src')
 shutil.copy(a.source_current.parent/'tools/make_wing_forest_texture.py',d)
 subprocess.run(['python',str(d/'make_wing_forest_texture.py')],cwd=d,check=True)
 assert (d/'src/wing_textures.h').read_bytes()==(a.source_current/'wing_textures.h').read_bytes()
print('PASS independently generated floor/bark tiles exact; lower red-gold appendage/orb tiles and all caption pages unchanged')
def img(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def lines(d,tag):return [x for x in (d/'trace.log').read_text().splitlines() if x.startswith(tag)]
def states(l):return [x.split(' packetbytes ')[0] for x in l]
def exact_frames(b,c,pattern='*.ppm'):
 fs=sorted(b.glob(pattern));assert fs
 assert {f.name for f in fs}=={f.name for f in c.glob(pattern)}
 for f in fs:assert (c/f.name).read_bytes()==f.read_bytes(),f
 return len(fs)
for fmt in ('exe','cue'):
 assert sum(l.startswith('PASS') for l in (a.capture_root/f'test-{fmt}.log').read_text().splitlines())==240
 b,c,o,n=[d/f'wingmodel-{fmt}' for d in (a.route_baseline,a.capture_root,a.old_off,a.new_off)]
 logs=[states(lines(x,'WINGMODEL ')) for x in (b,c,o,n)]
 assert all(x==logs[0] for x in logs) and len(logs[0])==67
 assert all(x.endswith('drop 0') for x in lines(c,'WINGMODEL '))
 assert lines(b,'WINGBENCH ')==['WINGBENCH idle 600 VBlanks updates 200 peak 30272 overflow 0']
 assert lines(c,'WINGBENCH ')==['WINGBENCH idle 600 VBlanks updates 200 peak 29600 overflow 0']
 assert lines(b,'WINGSTRESS ')==['WINGSTRESS 186 sampled advance updates, peak 31948 overflow 0']
 assert lines(c,'WINGSTRESS ')==['WINGSTRESS 186 sampled advance updates, peak 31740 overflow 0']
 names=[{f.name for f in d.glob('*.ppm')} for d in (b,c,o,n)]
 assert all(x==names[0] for x in names) and len(names[0])==67
 pixels=0
 for f in sorted(names[0]):
  x,y,u,v=[img(d/f) for d in (b,c,o,n)]
  assert np.array_equal(u,v),f
  m=np.any(x!=y,axis=2);so=np.any(x!=u,axis=2);sn=np.any(y!=v,axis=2)
  assert m.any() and not np.any(m&~(so|sn)),f
  pixels+=int(m.sum())
 assert pixels==2609324
 print(f'PASS {fmt}: 67 fixed-phase actual matched poses, {pixels} changes solely floor/bark material and light support; neutral backgrounds, tether, HUD and all actual gameplay states exact')
 print(f'PASS {fmt}: idle pace 200/600 VBlanks retained; 186 advance updates zero rejects, peak packet usage 31948->31740')
 for mode,tag,num in [('escortpacket','PACKET ',2816),('escortfirstpacket','PACKET ',256),('sandplant','SANDPACKET ',256),('sandrock','SANDROCKPACKET ',256),('sandlight','SANDLIGHTPACKET ',256),('firecorridor','FIREPACKET ',512),('fireleaf','FIRELEAFPACKET ',256),('fireoverhead','FIREOVERHEADPACKET ',256),('mooncorridor','MOONPACKET ',768)]:
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}'
  assert lines(b,tag)==lines(c,tag) and len(lines(c,tag))==num
  assert exact_frames(b,c)>0
  print(f'PASS {fmt}: {mode} {num} earlier stress records and captures exact')
 for m in ['humanexact','humanwalk','moonload','sandrocklate','fireboundary','witchactor','witch-idle','riddlepose']:
  assert exact_frames(a.baseline/f'{m}-{fmt}',a.capture_root/f'{m}-{fmt}')>0
 print(f'PASS {fmt}: current human, witch, riddle scene and other side route images unchanged')
# Selected source-local color quantiles from C178/205/210, differing
# viewpoints. The cyan foreground color remains a material target.
targets=[('wingmodel-page-2.ppm',(275,10,315,60),[[0,0,0],[0,0,0],[0,1,0],[1,3,1]]),
('wingmodel-page-2.ppm',(5,105,24,139),[[0,1,0],[0,9,0],[3,14,1],[12,28,3]]),
('wingmodel-run.ppm',(30,185,90,234),[[0,8,0],[0,9,0],[0,10,0],[0,10,1]]),
('wingmodel-steer.ppm',(105,185,145,230),[[0,98,62],[2,111,77],[6,118,86],[10,123,91]])]
def q(f,c):
 x,y,z,w=c
 return np.quantile(img(f)[y:w,x:z].reshape(-1,3),[.25,.5,.75,.9],axis=0).astype(int)
a0=a1=improved=0
for name,crop,target in targets:
 t=np.array(target);x=int(abs(q(a.baseline/"wingmodel-exe"/name,crop)-t).sum());y=int(abs(q(a.capture_root/"wingmodel-exe"/name,crop)-t).sum())
 a0+=x;a1+=y;improved+=y<x
 print(f'PASS local {name} selected RGB distance {x}->{y}')
assert improved==4 and a1<a0
print(f'PASS selected local RGB aggregate {a0}->{a1}, 4/4 improve including cyan foreground, not global fidelity percent')
paths=sorted(x for x in a.capture_root.glob('*.ppm') if (a.baseline/x.name).is_file());assert len(paths)>=320
diff=[x.name for x in paths if x.read_bytes()!=(a.baseline/x.name).read_bytes()]
assert len(diff)==22 and all(x.startswith('wing-') for x in diff),diff
print(f'PASS {len(paths)-len(diff)} matching unrelated full-suite frames identical; {len(diff)} intentional wing-material visible changes')

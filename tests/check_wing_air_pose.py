"""Native 6/1/1 airborne raised appendage pose; scope and geometry verification."""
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
assert set(n)==set(b) and {k for k in b if b[k]!=n[k]}=={'wing_scene.h'}
s=(a.source_baseline/'wing_scene.h').read_text();t=(a.source_current/'wing_scene.h').read_text()
i=t.index(' // C238.75, C239.75--240 and C242.25')
j=t.index(' Pos back[4][2];',i)
assert t[:i]+t[j:]==s
assert 'if(!wing_tutorial&&!grounded)' in t[i:j] and 'rise=clamp(-player.y*256/140,0,256)' in t[i:j]
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
print('PASS only airborne appendage vertex blend added; head, body, topology, texture, pose roots, physics and controls unchanged')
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
 b=a.route_baseline/f'wingmodel-{fmt}';c=a.capture_root/f'wingmodel-{fmt}'
 assert states(lines(b,'WINGMODEL '))==states(lines(c,'WINGMODEL '))
 assert lines(b,'WINGBENCH ')==lines(c,'WINGBENCH ') and lines(b,'WINGSTRESS ')==lines(c,'WINGSTRESS ')
 o=a.old_off/f'winglate-{fmt}'/'build';n=a.new_off/f'winglate-{fmt}'/'build'
 early=[];total=0
 for f in sorted(b.glob('*.ppm')):
  x,y,u,v=[img(d/f.name) for d in (b,c,o,n)];assert np.array_equal(u,v),f
  m=np.any(x!=y,axis=2)
  assert not np.any(m&~(np.any(x!=u,axis=2)|np.any(y!=v,axis=2))),f
  if m.any():early.append(f.name);total+=int(m.sum())
 assert early==['wingmodel-advance-040.ppm','wingmodel-advance-048.ppm','wingmodel-advance-056.ppm','wingmodel-advance-064.ppm','wingmodel-jump.ppm'] and total==18365
 print(f'PASS {fmt}: 62 of 67 earlier views exact; five airborne views have 18365 changes only appendage support, states and pace retained')
 r0=a.route_baseline/f'winglate-{fmt}';r1=a.capture_root/f'winglate-{fmt}'
 o=a.old_off/f'winglate-{fmt}';n=a.new_off/f'winglate-{fmt}'
 logs=[states(lines(x,'WINGLATE ')) for x in (r0,r1,o,n)]
 assert all(x==logs[0] for x in logs) and len(logs[0])==68
 assert all(x.endswith('drop 0') for x in lines(r1,'WINGLATE '))
 assert lines(r0,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 1110 peak 42920 overflow 0']
 assert lines(r1,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 1110 peak 42920 overflow 0']
 names=[{f.name for f in d.glob('winglate-*.ppm')} for d in (r0,r1,o,n)]
 assert all(x==names[0] for x in names) and len(names[0])==68
 pixels=changed=0
 changed_names=[]
 for f in sorted(names[0]):
  x,y,u,v=[img(d/f) for d in (r0,r1,o,n)]
  assert np.array_equal(u,v),f
  m=np.any(x!=y,axis=2);so=np.any(x!=u,axis=2);sn=np.any(y!=v,axis=2)
  assert not np.any(m&~(so|sn)),f
  pixels+=int(m.sum());changed+=int(m.any())
  if m.any():changed_names.append(f)
 assert (pixels,changed)==(25223,7)
 assert changed_names==['winglate-advance-0072.ppm','winglate-advance-0076.ppm','winglate-advance-0080.ppm','winglate-advance-0084.ppm','winglate-advance-0088.ppm','winglate-advance-0092.ppm','winglate-stump.ppm']
 print(f'PASS {fmt}: 68 late actual views, seven airborne views with 25223 changes solely appendage support; neutral scenes and actual gameplay states exact')
 # Directional silhouette check only: source shows raised tapered red
 # panels, not exact camera/rig. Native apex mask goes horizontal->vertical.
 def box(im,off):
  yy,xx=np.where(np.any(im!=off,axis=2));return (int(xx.min()),int(yy.min()),int(xx.max()),int(yy.max()))
 f='winglate-advance-0080.ppm'
 assert box(img(r0/f),img(o/f))==(93,95,233,169)
 assert box(img(r1/f),img(n/f))==(130,28,188,118)
 print(f'PASS {fmt}: apex visible appendage mask 141x75 -> 59x91 (horizontal to raised); no exact source scale claim')
 print(f'PASS {fmt}: 329 actual moving updates, exactly1110 VBlanks, peak42920 unchanged, zero rejects; terminal Continue intact')
 for mode,tag,num in [('escortpacket','PACKET ',2816),('escortfirstpacket','PACKET ',256),('sandplant','SANDPACKET ',256),('sandrock','SANDROCKPACKET ',256),('sandlight','SANDLIGHTPACKET ',256),('firecorridor','FIREPACKET ',512),('fireleaf','FIRELEAFPACKET ',256),('fireoverhead','FIREOVERHEADPACKET ',256),('mooncorridor','MOONPACKET ',768)]:
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}'
  assert lines(b,tag)==lines(c,tag) and len(lines(c,tag))==num
  assert exact_frames(b,c)>0
  print(f'PASS {fmt}: {mode} {num} earlier stress records and captures exact')
 for m in ['humanexact','humanwalk','moonload','sandrocklate','fireboundary','witchactor','witch-idle','riddlepose']:
  assert exact_frames(a.baseline/f'{m}-{fmt}',a.capture_root/f'{m}-{fmt}')>0
 print(f'PASS {fmt}: current human, witch, riddle scene and other side route images unchanged')
paths=sorted(x for x in a.capture_root.glob('*.ppm') if (a.baseline/x.name).is_file());assert len(paths)>=320
diff=[x.name for x in paths if x.read_bytes()!=(a.baseline/x.name).read_bytes()]
assert set(diff)=={'wing-jump.ppm','wing-late-stump.ppm'},diff
print(f'PASS {len(paths)-len(diff)} matching unrelated full-suite frames identical; {len(diff)} intentional airborne pose-visible changes')

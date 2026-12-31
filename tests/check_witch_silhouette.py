"""Preservation proof for source-guided witch model, native actual captures."""
from pathlib import Path
import argparse,hashlib,re
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','old','new','old_off','new_off'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,required=True)
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,required=True)
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
b,n=files(a.source_baseline),files(a.source_current)
assert set(b)==set(n) and {k for k in b if b[k]!=n[k]}=={'cat_witch_actor.h'}
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
print('PASS only witch visual model source changes; collision, dialogue, input, texture and all other scene code exact')
def img(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def lines(d,tag):return [x for x in (d/'trace.log').read_text().splitlines() if x.startswith(tag)]
def states(l):return [x.rsplit(' polys ',1)[0] for x in l]
def exact_frames(b,c,pattern='*.ppm'):
 fs=sorted(b.glob(pattern));assert fs
 assert {f.name for f in fs}=={f.name for f in c.glob(pattern)}
 for f in fs:assert (c/f.name).read_bytes()==f.read_bytes(),f
 return len(fs)
for fmt in ('exe','cue'):
 assert sum(l.startswith('PASS') for l in (a.capture_root/f'test-{fmt}.log').read_text().splitlines())==240
 for mode,tag,num in [('witchactor','WACTOR ',12),('witch-idle','WDIALOG IDLE ',32)]:
  old,new,off1,off2=[d/f'{mode}-{fmt}' for d in (a.old,a.new,a.old_off,a.new_off)]
  logs=[states(lines(x,tag)) for x in (old,new,off1,off2)]
  assert all(x==logs[0] for x in logs) and len(logs[0])==num
  if mode=='witchactor':assert 'frame 9000 ' in logs[0][0]
  fs=sorted(old.glob('*.ppm'));assert len(fs)==num
  changed=pixels=0
  for f in fs:
   x,y,u,v=[img(d/f.name) for d in (old,new,off1,off2)]
   assert np.array_equal(u,v),f
   m=np.any(x!=y,axis=2);so=np.any(x!=u,axis=2);sn=np.any(y!=v,axis=2)
   assert not np.any(m&~(so|sn)),f
   changed+=int(m.any());pixels+=int(m.sum())
  assert changed==num and pixels==(25899 if mode=='witchactor' else 14323)
  print(f'PASS {fmt} {mode}: {num} paired fixed-update actual captures, {pixels} changes solely witch model support; all other pixels and traced pose/game state identical')
 # Normal controller route separately checks real measured performance.
 x=(a.baseline/f'test-{fmt}.log').read_text();y=(a.capture_root/f'test-{fmt}.log').read_text()
 assert re.findall(r'600 VBlanks(?:, updates)? (\d+)',x)==re.findall(r'600 VBlanks(?:, updates)? (\d+)',y)
 assert re.findall(r'PASS C witch 600 VBlanks, updates (\d+) max polygons \d+ overflow (\d+)',x)==[('300','0')]
 assert re.findall(r'PASS C witch 600 VBlanks, updates (\d+) max polygons \d+ overflow (\d+)',y)==[('300','0')]
 print(f'PASS {fmt}: normal actual dialogue update pace 300/600 VBlanks retained, no GPU overflow')
 for mode,tag,num in [('escortpacket','PACKET ',2816),('escortfirstpacket','PACKET ',256),('sandplant','SANDPACKET ',256),('sandrock','SANDROCKPACKET ',256),('sandlight','SANDLIGHTPACKET ',256),('firecorridor','FIREPACKET ',512),('fireleaf','FIRELEAFPACKET ',256),('fireoverhead','FIREOVERHEADPACKET ',256),('mooncorridor','MOONPACKET ',768)]:
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}'
  assert lines(b,tag)==lines(c,tag) and len(lines(c,tag))==num
  assert exact_frames(b,c)>0
  print(f'PASS {fmt}: {mode} {num} earlier stress records and captures exact')
 for m in ['humanexact','humanwalk','moonload','sandrocklate','fireboundary']:
  assert exact_frames(a.baseline/f'{m}-{fmt}',a.capture_root/f'{m}-{fmt}')>0
 print(f'PASS {fmt}: current model, moon load and other later route images unchanged')
paths=sorted(x for x in a.capture_root.glob('*.ppm') if (a.baseline/x.name).is_file());assert len(paths)>=320
diff=[x.name for x in paths if x.read_bytes()!=(a.baseline/x.name).read_bytes()]
expected={'cat-control-circle.ppm','cat-control-square.ppm','cat-startle.ppm','cat-swipe.ppm','witch-approach.ppm','witch-door.ppm','witch-first.ppm','witch-items.ppm','witch-repeat.ppm','witch-spore-prompt.ppm','witch-spores.ppm'}
assert set(diff)==expected,(len(diff),diff)
print(f'PASS {len(paths)-len(diff)} matching unrelated full-suite frames identical; {len(diff)} intentional witch-visible changes')

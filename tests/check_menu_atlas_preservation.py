"""Verify current native images outside the serialized menu atlas."""
from pathlib import Path
import argparse,hashlib
import numpy as np
from PIL import Image
p=argparse.ArgumentParser();p.add_argument('baseline',type=Path);p.add_argument('--source-baseline',type=Path,default=Path('release/v067/verify/src'));p.add_argument('--source-current',type=Path,default=Path('src'));p.add_argument('--capture-root',type=Path,default=Path('build'));a=p.parse_args()
def same(x,y):return np.array_equal(np.array(Image.open(x)),np.array(Image.open(y)))
root=Path(__file__).resolve().parents[1]
old={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in a.source_baseline.iterdir() if f.is_file()}
new={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in a.source_current.iterdir() if f.is_file()}
assert set(old)==set(new) and {k for k in old if old[k]!=new[k]}=={'menu_textures.h','menu_scene.h'}
print('PASS all native source files unchanged except the two menu serialization files')
for fmt in ('exe','cue'):
 total=0
 for mode,wanted in [('catframe',52),('catmodel',8),('catground',4),('cattrunk',8),('catreplay',2),('forestreplay',2),('horizon',26),('witchpath',16),('witchactor',12),('witch-idle',32)]:
  old=a.baseline/f'{mode}-{fmt}';new=a.capture_root/f'{mode}-{fmt}'
  fs=list(old.glob('*.ppm'));assert len(fs)==wanted,(mode,len(fs))
  assert all(same(f,new/f.name) for f in fs),mode
  total+=len(fs)
 for side in ('left','right'):
  f=a.baseline/f'witch-entry/{side}-{fmt}/view.ppm';q=a.capture_root/f'witch-entry/{side}-{fmt}/view.ppm'
  assert same(f,q),f;total+=1
 assert total==164
 print(f'PASS {fmt}: all {total} native gameplay, conversation, idle, lateral, and camera/flight captures pixel-identical to v0.67')
 log=(a.capture_root/f'test-{fmt}.log').read_text()
 for s in ('PASS C witch 600 VBlanks, updates 300 max polygons 1274 overflow 0','PASS C daylight 600 VBlanks updates 150 max polygons 1437 overflow 0','bird approach move: 232 VBlanks, 45 simulation updates, x1485 z5583 y-310'):
  assert s in log
 assert sum(x.startswith('PASS') for x in log.splitlines())==240
 print(f'PASS {fmt}: all 240 controls, later route performance and bird timing exact')

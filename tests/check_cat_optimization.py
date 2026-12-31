"""Conservative renderer optimisation must preserve actual native poses."""
from pathlib import Path
import argparse,re
from PIL import Image
import numpy as np
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
a=p.parse_args()
for fmt in ('exe','cue'):
 total=0
 for mode in ('catframe','catmodel','catreplay','forestreplay'):
  prior=a.baseline/f'{mode}-{fmt}';current=a.capture_root/f'{mode}-{fmt}'
  files=sorted(prior.glob('*.ppm'));assert files
  for f in files:
   x=np.asarray(Image.open(f));y=np.asarray(Image.open(current/f.name))
   assert np.array_equal(x,y),(fmt,mode,f.name,int(np.any(x!=y,2).sum()))
  total+=len(files)
 print(f'PASS {fmt}: {total} native optimized model/camera/replay captures pixel-identical to unoptimized candidate')
 # These are observed VBlank benchmarks from the same complete normal
 # input route, not a claim about physical-hardware or original frame rate.
 def rates(root):
  s=(root/f'test-{fmt}.log').read_text()
  result={}
  for area in ('cat','witch','pond','daylight'):
   m=re.search(r'PASS C '+area+r' 600 VBlanks(?:,)? (?:updates )?(\d+)(?: ticks)? max (?:([0-9]+) polys|polygons ([0-9]+)) overflow (\d+)',s)
   assert m and int(m[4])==0,(fmt,area)
   result[area]=int(m[1])
  return result
 old,new=rates(a.baseline),rates(a.capture_root)
 assert old=={'cat':300,'witch':300,'pond':200,'daylight':150},(fmt,old)
 assert new=={'cat':600,'witch':300,'pond':300,'daylight':150},(fmt,new)
 print(f'PASS {fmt}: VBlank route rates cat {old["cat"]}->{new["cat"]}, pond {old["pond"]}->{new["pond"]}; witch/day unchanged, no overflow')


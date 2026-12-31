"""Protect visible bloom support while discarding closed-mesh backfaces."""
from pathlib import Path
import argparse
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('rejected','corrected','rejected_off','corrected_off'):p.add_argument(v,type=Path)
a=p.parse_args()
def read(q,f,fmt):return np.array(Image.open(q/f'escortbloom-{fmt}'/f).convert('RGB'))
for fmt in ('exe','cue'):
 total=np.zeros(3,dtype=np.int64)
 for f in sorted((a.rejected/f'escortbloom-{fmt}').glob('*.ppm')):
  o,n,b,c=[read(q,f.name,fmt) for q in (a.rejected,a.corrected,a.rejected_off,a.corrected_off)]
  assert np.array_equal(b,c)
  d=(o!=n).any(2);old=(o!=b).any(2);new=(n!=c).any(2)
  total+=np.array([d.sum(),(old&~new).sum(),(new&~old).sum()])
 assert list(total)==[793,6,45],total
 print(f'PASS {fmt}: front-face correction changes 793 sampled pixels, only 6 lose former support and 45 gain support; closed silhouette retained, local off backgrounds exact')
old=(a.rejected/'escortpacket-exe'/'trace.log').read_text()
assert 'PACKETTOTAL overflow 135 cap 114688' in old
for fmt in ('exe','cue'):
 new=(a.corrected/f'escortpacket-{fmt}'/'trace.log').read_text()
 assert 'PACKETTOTAL overflow 0 cap 114688' in new
 rows=[l.split() for l in new.splitlines() if l.startswith('PACKET ')]
 assert len(rows)==2816 and max(int(r[8]) for r in rows)==100864 and all(int(r[-1])==0 for r in rows)
 print(f'PASS {fmt}: rejected trial overflow 135 -> corrected zero, peak 100864/114688, 13824 bytes margin')

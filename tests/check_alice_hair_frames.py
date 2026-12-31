"""C normal-form shape regression in native orbit frames; not a similarity score."""
from pathlib import Path
from PIL import Image
import numpy as np
import argparse
root=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--capture-root',type=Path,default=root/'build');args=p.parse_args()
def bbox(view,box):
    a=np.asarray(Image.open(args.capture_root/f'day-model-{view}.ppm').convert('RGB').crop(box),dtype=np.int16)
    r,g,b=a.transpose(2,0,1)
    mask=(r>90)&(r>g*2.35)&(g>b+7)&(g<90)&(r-b>65)
    y,x=np.where(mask)
    return int(np.ptp(x)+1),int(np.ptp(y)+1),len(x)
# Range excludes the yellow-brown scene bark and the more muted face/handle.
# v0.47 raises the crown as seen in the preserved PS1 stills; the side
# height target changes deliberately, while lateral width remains bounded.
for view,box,limits in [
    ('rear',(96,35,224,116),(75,93,53,70,2600,3500)),
    ('side',(120,26,220,117),(42,60,66,81,1550,2350)),
    ('front',(96,33,224,118),(60,80,45,63,1250,1800))
]:
    lo,hi,lh,hh,ln,hn=limits
    candidates=[view]
    if view=='side':
        candidates += [f'side-sway-{i:02d}' for i in range(28)]
    samples=[(name,bbox(name,box)) for name in candidates]
    good=[(name,(w,h,n)) for name,(w,h,n) in samples if lo<=w<=hi and lh<=h<=hh and ln<=n<=hn]
    assert good,(view,samples)
    name,(w,h,n)=good[0]
    print(f'PASS {view}: red span {w}x{h}; {n} pixels; {name}; {len(good)}/{len(samples)} in current silhouette bounds')

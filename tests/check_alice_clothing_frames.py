"""Rendered C overalls and shoes; compare material classes, not source fidelity."""
from pathlib import Path
from PIL import Image
import numpy as np
root=Path(__file__).resolve().parents[1]
def counts(view,box):
    a=np.asarray(Image.open(root/f'build/day-model-{view}.ppm').convert('RGB').crop(box),dtype=np.int16)
    r,g,b=a.transpose(2,0,1)
    pale=(r>115)&(g>115)&(b>95)&(abs(r-g)<45)&(abs(g-b)<45)
    cyan=(b>125)&(g>85)&(r<110)&(g-r>45)&(b-g<90)
    blue=(b>85)&(b-r>50)&(b-g>35)
    mask=pale|cyan|blue
    y,x=np.where(mask)
    return int(pale.sum()),int(cyan.sum()),int(blue.sum()),int(np.ptp(x)+1),int(np.ptp(y)+1)
p,c,b,w,h=counts('front',(138,149,181,183))
# v0.45: close PS1 stills establish blue toes and a pale sole, rather
# than the older large pale toe panel. Require the corrected colors.
assert 45<p<160 and c>60 and b>700 and w>=38,(p,c,b,w,h)
print(f'PASS footwear front: pale={p}, cyan={c}, blue={b}; span={w}x{h}')
p,c,b,w,h=counts('side',(134,148,170,184))
assert p>60 and c>65 and b>500 and h>=30,(p,c,b,w,h)
print(f'PASS footwear side: pale={p}, cyan={c}, blue={b}; span={w}x{h}')
p,c,b,w,h=counts('rear',(134,146,181,177))
assert p>65 and c>65 and b>500 and w>=38,(p,c,b,w,h)
print(f'PASS footwear rear: pale={p}, blue={b}; span={w}x{h}')
p,c,b,w,h=counts('front',(145,116,173,136))
assert p>145 and b>150,(p,c,b,w,h)
print(f'PASS pale shirt and blue bib: pale={p}, blue={b}')

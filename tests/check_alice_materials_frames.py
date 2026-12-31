"""Checks new native material atlas and corrected shoe color layout."""
from pathlib import Path
from PIL import Image
import numpy as np
import re,hashlib
root=Path(__file__).resolve().parents[1]
src=(root/'src/day_alice_clothing_texture.h').read_text()
raw=[int(v,16) for v in re.findall(r'0x[0-9a-f]{4}',src)]
assert len(raw)==4096 and min(raw)>0 and max(raw)<32768 and len(set(raw))==80
assert hashlib.sha256(b"".join(v.to_bytes(2,"little") for v in raw)).hexdigest()=="454f75c59b73df04446a0dee89d2b85c534a5393840b3f05b056f6fee225abb5"
print(f'PASS native clothing atlas: {len(raw)} opaque RGB555 texels, {len(set(raw))} colors, SHA256 {hashlib.sha256(b"".join(v.to_bytes(2,"little") for v in raw)).hexdigest()}')
def parts(view,box):
 a=np.asarray(Image.open(root/f'build/day-model-{view}.ppm').convert('RGB').crop(box),dtype=np.int16)
 r,g,b=a.transpose(2,0,1)
 pale=(r>115)&(g>115)&(b>95)&(abs(r-g)<45)&(abs(g-b)<45)
 cyan=(b>125)&(g>85)&(r<110)&(g-r>45)&(b-g<90)
 blue=(b>85)&(b-r>50)&(b-g>35)
 return a,pale,cyan,blue
a,p,c,b=parts('front',(138,149,181,183))
assert p[27:].sum()>25 and p[:27].sum()<95 and b[20:27].sum()>180 and np.where(c)[0].mean()<17
print(f'PASS corrected boot layout: sole pale={p[27:].sum()}, blue toe={b[20:27].sum()}, cyan center y={np.where(c)[0].mean():.1f}')
a,p,c,b=parts('front',(145,116,173,136))
colors=len(set(map(tuple,a[b])))
assert p.sum()>145 and colors>30
print(f'PASS mapped blue fabric and pale shirt: {colors} blue colors, {p.sum()} pale pixels')
a,p,c,b=parts('front-quarter',(133,120,190,181))
colors=len(set(map(tuple,a[b])))
assert b.sum()>1000 and c.sum()>60 and p.sum()>140 and colors>45
print(f'PASS three-quarter materials: blue={b.sum()}, cyan={c.sum()}, pale={p.sum()}, {colors} blue colors')

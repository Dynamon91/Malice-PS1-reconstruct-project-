"""Check the two independent RGB555 expression maps and native face phases."""
from pathlib import Path
import re
import numpy as np
from PIL import Image
root=Path(__file__).resolve().parents[1]
src=(root/'src/day_alice_textures.h').read_text()
tex={}
for name,body in re.findall(r'uint16_t (\w+)\[4096\].*?\{(.*?)\};',src,re.S):
    raw=np.array([int(v,16) for v in re.findall(r'0x[0-9a-f]{4}',body)],dtype=np.uint16)
    tex[name]=np.stack(((raw&31)<<3,((raw>>5)&31)<<3,((raw>>10)&31)<<3),axis=-1).reshape(64,64,3).astype(np.int16)
a,b=tex['day_alice_face'],tex['day_alice_blink']
y,x=np.where(np.any(a!=b,axis=2))
assert len(x)>700 and x.min()>=8 and x.max()<=55 and y.min()>=19 and y.max()<=45
print(f'PASS expression map differences localized: {len(x)} texels, extent x{x.min()}-{x.max()} y{y.min()}-{y.max()}')
def green(a):
    r,g,b=a.transpose(2,0,1)
    return (g>r+15)&(g>b+15)&(g>65)
ga,gb=green(a),green(b)
assert ga[:,:32].sum()>65 and ga[:,32:].sum()>65 and gb.sum()<8
print(f'PASS green iris regions: open={ga.sum()}, closed={gb.sum()}')
def crop(view,box):
    return np.asarray(Image.open(root/f'build/day-model-face-{view}.ppm').convert('RGB').crop(box),dtype=np.int16)
m=green(crop('open',(145,88,174,108)))
assert m[:,:14].sum()>25 and m[:,14:].sum()>25
print(f'PASS rendered eyes open: {m[:,:14].sum()} left and {m[:,14:].sum()} right green pixels')
m=green(crop('blink',(145,88,174,108)))
assert m.sum()<8
print(f'PASS rendered eyelids closed: {m.sum()} residual green pixels')
delta=np.any(crop('open',(143,90,176,112))!=crop('blink',(143,90,176,112)),axis=2).sum()
assert delta>250
print(f'PASS native expression transition: {delta} changed face-region pixels')

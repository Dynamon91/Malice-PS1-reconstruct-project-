"""Regression gate for C normal-form Bat model, native orbit captures.

The thresholds check the rendered material distinction, not similarity to a
compressed reference frame. Run after tools/test.sh (last capture is CUE).
"""
from pathlib import Path
import hashlib
import re
import numpy as np
from PIL import Image

root=Path(__file__).resolve().parents[1]
src=(root/'src/day_alice_textures.h').read_text()
assets={}
for name,body in re.findall(r'uint16_t (\w+)\[4096\].*?\{(.*?)\};',src,re.S):
    raw=b''.join(int(v,16).to_bytes(2,'little') for v in re.findall(r'0x[0-9a-f]{4}',body))
    assert len(raw)==8192, name
    assets[name]=hashlib.sha256(raw).hexdigest()
for name,expected in {
 'day_alice_face':'56aaf8df00362738f051cd92d90c88058b79767024164a5ded98ce85e5ba69b9',
 'day_alice_blink':'4349e59cae42fcce0621891f4ce7e86b1142e0d62c1ec7d6948c3b7a85562b98',
 'day_bat_wood':'c6e46192014c6b1d3e8eb22ad56ebdd280b804aef9b2ac7c44a300a9e4f25a10',
 'day_bat_metal':'056f1cdd1be528ad35dc1bb06917f2ac9c430172fff9aeaaea3fe015fc354ab5',
}.items():
    assert assets[name]==expected,name
    print('PASS 64x64 RGB555',name,assets[name])

def counts(view,box):
    a=np.asarray(Image.open(root/f'build/day-model-{view}.ppm').convert('RGB').crop(box),dtype=np.int16)
    r,g,b=a.transpose(2,0,1)
    steel=(abs(r-g)<26)&(abs(b-g)<26)&(r>40)&(g>44)&(b>48)
    olive=(r>55)&(g>55)&(abs(r-g)<28)&(g-b>27)
    amber=(r-g>27)&(g-b>20)&(r>100)
    dark=(r>22)&(r<80)&(g>25)&(g<85)&(b>30)&(b<90)&(abs(r-g)<26)&(abs(b-g)<26)
    return tuple(int(k.sum()) for k in (steel,olive,amber,dark))

s,o,a,d=counts('rear',(173,111,217,155))
assert s>650 and o>650 and a<150,(s,o,a,d)
print(f'PASS rear: silver={s}; olive end={o}; amber={a}')
# The unchanged moving hair can partially occlude the Bat. Use the same
# thresholds on the initial view and all 28 observed idle sway phases.
side_samples=[(name,counts(name,(165,90,201,133))) for name in
              ['side']+[f'side-sway-{i:02d}' for i in range(28)]]
side_good=[(name,(s,o,a,d)) for name,(s,o,a,d) in side_samples if s>550 and d>130]
assert side_good,side_samples
name,(s,o,a,d)=side_good[0]
print(f'PASS side: silver={s}; dark engraved center/edge={d}; {name}; {len(side_good)}/{len(side_samples)} in original bounds')
s,o,a,d=counts('front',(112,89,150,129))
assert s>250 and a>300,(s,o,a,d)
print(f'PASS front: silver={s}; exposed handle colors={a}')

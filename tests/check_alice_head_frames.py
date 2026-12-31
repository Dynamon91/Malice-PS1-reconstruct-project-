"""Verifies independently textured hair surfaces and integrated band in native output."""
from pathlib import Path
import re
import hashlib
import numpy as np
from PIL import Image
root=Path(__file__).resolve().parents[1]
src=(root/'src/day_alice_hair_texture.h').read_text()
raw=[int(v,16) for v in re.findall(r'0x[0-9a-f]{4}',src)]
assert len(raw)==4096 and min(raw)>0 and max(raw)<32768 and len(set(raw))>40
print(f'PASS opaque RGB555 hair atlas: {len(raw)} texels, {len(set(raw))} colors, SHA256 {hashlib.sha256(b"".join(v.to_bytes(2,"little") for v in raw)).hexdigest()}')
def red(view,box):
 a=np.asarray(Image.open(root/f'build/day-model-{view}.ppm').convert('RGB').crop(box),dtype=np.int16)
 r,g,b=a.transpose(2,0,1);m=(r>90)&(r>g*1.7)&(g>b+5)&(r-b>65)
 return int(m.sum()),len(set(map(tuple,a[m])))
n,c=red('rear',(145,84,171,111))
assert n>500 and c>24,(n,c)
print(f'PASS textured scalp rear: {n} red-class pixels, {c} native colors')
n,c=red('rear',(121,62,143,98))
assert n>450 and c>35,(n,c)
print(f'PASS textured left lock: {n} red-class pixels, {c} native colors')
a=np.asarray(Image.open(root/'build/day-model-face-open.ppm').convert('RGB').crop((135,66,182,89)),dtype=np.int16)
r,g,b=a.transpose(2,0,1);m=(b>g+40)&(g>40)&(g<160)&(r<80)&(b<240)&(r>20)
runs=[]
for row in m:
 longest=cur=0
 for v in row:
  cur=cur+1 if v else 0
  longest=max(cur,longest)
 runs.append(longest)
assert m.sum()>170 and max(runs)>=25,(m.sum(),max(runs))
print(f'PASS integrated frontal blue band: {m.sum()} pixels; longest contiguous row {max(runs)}')

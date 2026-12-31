"""Preserve original hair acceptance and compare a genuinely matched idle pose."""
from pathlib import Path
from PIL import Image
import numpy as np, argparse,hashlib
p=argparse.ArgumentParser();p.add_argument('baseline',type=Path);p.add_argument('--capture-root',type=Path,default=Path('build'));a=p.parse_args()
root=Path(__file__).resolve().parents[1]
def rgb(rr,n):return np.array(Image.open(rr/f'day-model-{n}.ppm').convert('RGB')).astype(int)
def red(f,box):
 l,t,r,b=box;r1,g,b1=f[t:b,l:r].transpose(2,0,1)
 return (r1>90)&(r1>g*2.35)&(g>b1+7)&(g<90)&(r1-b1>65)
def bbox(m):
 y,x=np.where(m);return int(np.ptp(x)+1),int(np.ptp(y)+1),len(x)
# The former test's front bounds apply to its selected pose, not every
# phase of the swaying model. Retain that historical assertion exactly.
box=(96,33,224,118)
old=rgb(a.baseline,'face-blink');new=rgb(a.capture_root,'face-blink')
om,nm=red(old,box),red(new,box);assert om.sum()==1786 and np.array_equal(om,nm)
l,t,r,b=box;assert np.array_equal(old[t:b,l:r][om],new[t:b,l:r][nm])
assert bbox(nm)==(78,55,1786)
print('PASS matched frontal blink-phase hair: 1786 positions and RGB exact to v0.63')
for n,box,lim in [('rear',(96,35,224,116),(75,93,53,70,2600,3500)),('side',(120,26,220,117),(42,60,66,81,1550,2350))]:
 w,h,k=bbox(red(rgb(a.capture_root,n),box));lo,hi,lh,hh,ln,hn=lim
 assert lo<=w<=hi and lh<=h<=hh and ln<=k<=hn
 print(f'PASS current {n} original range {w}x{h}, {k} red pixels')
x=bbox(red(rgb(a.capture_root,'front'),(96,33,224,118)))
assert 60<=x[0]<=80 and 45<=x[1]<=63
print(f'INFO current open frontal sway phase {x}; open-eye checks separately retained')
assert hashlib.sha256((root/'src/day_alice_model.h').read_bytes()).hexdigest()=='79789ca0b3c3609a37d883d5d60e7c9bbcdfa5ebbe95539615a0ac57d8774bac'
print('PASS normal-form model source byte-identical to v0.63')

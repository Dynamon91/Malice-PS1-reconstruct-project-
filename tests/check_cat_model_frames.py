"""Frame-level regression for the revised feline head. All samples use pad
orbit, not a reference overlay. Bounds are conservative native head ROIs."""
from pathlib import Path
import argparse,re
from PIL import Image
import numpy as np
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
a=p.parse_args()
bounds=[(143,117,176,152),(107,121,142,163),(81,140,120,190),
        (93,168,139,230),(139,189,188,240),(184,162,231,226),
        (195,136,237,186),(172,120,209,161)]
def frame(root,fmt,i):
 return np.asarray(Image.open(root/f'catmodel-{fmt}'/f'catmodel-{i}.ppm')).astype(np.int32)
def trace(root,fmt):
 path=root/f'catmodel-{fmt}'/'trace.log'
 return [tuple(map(int,m.groups())) for m in re.finditer(r'^CATMODEL (\d+) yaw (\d+) frame (\d+) heading (\d+) polys (\d+) root (-?\d+) (-?\d+) (-?\d+)$',path.read_text(),re.M)]
def green(x):return (x[:,:,1]>x[:,:,0]+30)&(x[:,:,1]>x[:,:,2]+30)&(x[:,:,1]>90)
def pale(x):return (x[:,:,0]>120)&(x[:,:,1]>140)&(x[:,:,2]>120)&(abs(x[:,:,0]-x[:,:,1])<70)
total=0
for i,(l,t,r,b) in enumerate(bounds):
 old=frame(a.baseline,'exe',i);new=frame(a.capture_root,'exe',i)
 assert np.array_equal(old,frame(a.baseline,'cue',i))
 assert np.array_equal(new,frame(a.capture_root,'cue',i))
 diff=np.any(old!=new,2);outside=diff.copy();outside[t:b,l:r]=False
 assert not outside.any(),(i, int(outside.sum()))
 assert diff.sum()>300
 region=np.zeros(diff.shape,bool);region[t:b,l:r]=True
 ng=int((green(new)&region).sum());og=int((green(old)&region).sum())
 pw=int((pale(new)&region).sum());op=int((pale(old)&region).sum())
 if i in (3,4,5):assert ng>=18 and ng>og and pw>=130 and pw>op,(i,ng,og,pw,op)
 total+=int(diff.sum())
 print(f'PASS orbit {i}: {diff.sum()} changed head pixels, outside exact; green {og}->{ng}, pale {op}->{pw}; EXE=CUE')
for fmt in ('exe','cue'):
 old=trace(a.baseline,fmt);new=trace(a.capture_root,fmt)
 assert len(old)==len(new)==8
 assert all(x[:4]+x[5:]==y[:4]+y[5:] for x,y in zip(old,new))
 assert all(abs(x[4]-y[4])<=20 for x,y in zip(old,new))
 print(f'PASS {fmt}: all eight player roots, headings, simulation ticks and camera yaw identical; packet variation <=20')
print(f'PASS {total} changed pixels restricted to head across eight angles; no environment/body changes')

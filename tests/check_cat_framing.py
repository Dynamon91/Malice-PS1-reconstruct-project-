"""Fixed-camera model regression and actual-pad orbit/animation framing."""
from pathlib import Path
import argparse,re
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path)
p.add_argument('geometry',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
a=p.parse_args()
bounds=[(139,119,180,185),(108,121,163,195),(82,135,159,207),
        (93,153,167,235),(136,168,188,240),(155,150,231,232),
        (162,133,236,206),(154,119,207,194)]
def frame(root,mode,fmt,name):return np.asarray(Image.open(root/f'{mode}-{fmt}'/f'{mode}-{name}.ppm')).astype(np.int32)
def cat_trace(root,fmt):
 path=root/f'catmodel-{fmt}'/'trace.log'
 return [tuple(map(int,m.groups())) for m in re.finditer(r'^CATMODEL (\d+) yaw (\d+) frame (\d+) heading (\d+) polys (\d+) root (-?\d+) (-?\d+) (-?\d+)$',path.read_text(),re.M)]
def delta(x,y):return np.any(x!=y,2)
def markers(d):
 r,g,b=d.transpose(2,0,1)
 return ((r>105)&(r>g+35)&(g<110)&(r>b+25))|((r>105)&(g>90)&(b>100)&(r<b+70)&(r>g-40))
def pale(d):
 r,g,b=d.transpose(2,0,1)
 return (r>120)&(g>120)&(b>120)&(abs(r-g)<60)&(abs(r-b)<70)
total=0
for i,(l,t,r,b) in enumerate(bounds):
 old=frame(a.baseline,'catmodel','exe',i);new=frame(a.geometry,'catmodel','exe',i)
 assert np.array_equal(old,frame(a.baseline,'catmodel','cue',i))
 assert np.array_equal(new,frame(a.geometry,'catmodel','cue',i))
 diff=delta(old,new);outside=diff.copy();outside[t:b,l:r]=False
 assert not outside.any(),(i, int(outside.sum()))
 assert diff.sum()>800
 total+=int(diff.sum())
 print(f'PASS fixed-camera orbit {i}: {diff.sum()} changed head/body pixels, outside exact; EXE=CUE')
for fmt in ('exe','cue'):
 old=cat_trace(a.baseline,fmt);new=cat_trace(a.geometry,fmt)
 assert len(old)==len(new)==8
 assert all(x[:4]+x[5:]==y[:4]+y[5:] for x,y in zip(old,new))
 assert all(abs(x[4]-y[4])<=24 for x,y in zip(old,new))
 print(f'PASS {fmt}: eight fixed-camera roots, headings, simulation ticks and yaw identical; packet variation <=24')
# Sides preserve the tip while shortening head/body extent at identical view.
for n in [2,6]:
 def width(f):
  m=markers(f);m[:90]=False
  y,x=np.where(m);return int(x.min()),int(x.max()),int(x.max()-x.min()+1)
 old=width(frame(a.baseline,'catmodel','exe',n));new=width(frame(a.geometry,'catmodel','exe',n))
 assert old[2]-new[2]>=15
 assert (old[1]==new[1] if n==2 else old[0]==new[0])
 print(f'PASS side {n}: apparent total length {old[2]} -> {new[2]} px; tail endpoint unchanged')
old=frame(a.baseline,'catmodel','exe',4);new=frame(a.geometry,'catmodel','exe',4)
def counts(f,boxes):
 return tuple(int(pale(f[t:b,l:r]).sum()) for l,t,r,b in boxes)
o=counts(old,[(140,194,153,213),(171,194,183,213)])
n=counts(new,[(141,177,154,197),(171,175,185,197)])
assert o==(8,2) and n==(58,59)
print(f'PASS frontal inner ears: {o} -> {n} visible pale pixels; subdivided front, no decal overlay')
print(f'PASS {total} changed pixels confined to eight head/body regions; outside, including tail brush, exact')
# Live camera: normal and zoom, 8 yaw samples each, 6 samples for each
# flip/startle/swipe. Keep the same controller simulation trace.
names=[f'{z}-orbit-{i}' for z in range(2) for i in range(8)]+[f'{z}-act{act}-{i}' for z in range(2) for act in range(3) for i in range(6)]
def framing(f):
 m=markers(f)
 # Exclude HUD heart at upper left. The central-region skin/cheek
 # palette is distinct from this scene's dark green ground and yellow gems.
 m[:45,:90]=False;m[:,:50]=False;m[:,270:]=False
 y,x=np.where(m);assert len(y)>150
 return int(x.min()),int(y.min()),int(x.max()),int(y.max())
def trace(root,fmt):
 s=(root/f'catframe-{fmt}'/'trace.log').read_text()
 return [m.groups() for m in re.finditer(r'^CATFRAME (\d) (orbit|act\d) (\d) frame (\d+) yaw (\d+) root (-?\d+) (-?\d+) (-?\d+) heading (\d+) age (\d+) flips (\d+) startles (\d+) swipes (\d+) polys (\d+)$',s,re.M)]
for fmt in ('exe','cue'):
 old=trace(a.baseline,fmt);new=trace(a.capture_root,fmt)
 assert len(old)==len(new)==52 and all(x[:-1]==y[:-1] for x,y in zip(old,new))
 print(f'PASS {fmt}: 52 camera poses retain exact roots, headings, yaw, simulation phase and action counts')
oldclipped=newclipped=0;ys=[];xs=[]
for name in names:
 old=frame(a.baseline,'catframe','exe',name);new=frame(a.capture_root,'catframe','exe',name)
 assert np.array_equal(old,frame(a.baseline,'catframe','cue',name))
 assert np.array_equal(new,frame(a.capture_root,'catframe','cue',name))
 oldbox=framing(old);newbox=framing(new)
 oldclipped+=oldbox[1]<=1 or oldbox[3]>=239
 newclipped+=newbox[1]<=1 or newbox[3]>=239
 assert 5<=newbox[1]<=newbox[3]<=234,(name,newbox)
 assert 50<newbox[0]<=newbox[2]<269,(name,newbox)
 ys.extend((newbox[1],newbox[3]));xs.extend((newbox[0],newbox[2]))
 print(f'PASS framing {name}: old {oldbox}, new {newbox}; EXE=CUE')
assert oldclipped==31 and newclipped==0
print(f'PASS {oldclipped} -> {newclipped} edge-touching frames of 52; new marker extents x{min(xs)}..{max(xs)} y{min(ys)}..{max(ys)}')
# v0.60 scene-entry bug must remain corrected after the camera change.
for fmt in ('exe','cue'):
 old=frame(a.capture_root,'catreplay',fmt,'before');new=frame(a.capture_root,'catreplay',fmt,'after')
 assert np.array_equal(old,new)
 print(f'PASS {fmt} daylight/cat replay at fixed idle phase: all 76800 pixels exact')

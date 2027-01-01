"""Camera-only cap invitation and early ride regression against v190."""
from pathlib import Path
import numpy as np
from PIL import Image
import sys,re
old,new=map(Path,sys.argv[1:3])
for p in (old/'src').iterdir():
 if p.name not in ('calibration.c','day_scene.h'):
  assert p.read_bytes()==(new/'src'/p.name).read_bytes(),p.name
a,b=[(p/'src/calibration.c').read_text() for p in (old,new)]
b=b.replace('\nstatic int day_cap_camera_weight(void);','')
i=b.index(' // C602–606: low cap invitation framing');j=b.index(' int moon_camera_focal=210;',i)
assert b[:i]+b[j:]==a
a,b=[(p/'src/day_scene.h').read_text() for p in (old,new)]
i=b.index('/* Presentation-only blend;');j=b.index('static unsigned day_haze,',i)
b=b[:i]+b[j:]
b=b.replace('int sy=-mul(96,day_haze),bottom=120+mul(25,day_cap_camera_weight());setXY4(p,x0,sy,x1,sy,x0,bottom+sy,x1,bottom+sy);','int sy=-mul(96,day_haze);setXY4(p,x0,sy,x1,sy,x0,120+sy,x1,120+sy);')
assert b==a
print('PASS only camera presentation and panorama height changed; movement, caption, jump, ride, collision, original timing untouched')
def lines(p):return (p/'trace.log').read_text().splitlines()
def state(s):return re.sub(r' cam -?\d+ -?\d+ -?\d+','',s)
def records(p):return [l for l in lines(p) if l.startswith(('CAP ','FLIGHT '))]
def viewdiff(a,b):
 diffs=[]
 for p in sorted((a/'build').glob('*.ppm')):
  q=b/'build'/p.name;assert q.exists(),q
  if p.read_bytes()!=q.read_bytes():
   x,y=map(lambda f:np.asarray(Image.open(f)),[p,q]);diffs.append((p.name,int(np.any(x!=y,2).sum())))
 return len(list((a/'build').glob('*.ppm'))),diffs
for fmt in ('exe','cue'):
 for mode,oldmode,newmode in [('invite','invite-camera','invite-camera3'),('orbit','invite-orbit','invite-orbit')]:
  a=old/'build'/f'{oldmode}-{fmt}';b=new/'build'/f'{newmode}-{fmt}'
  x,y=records(a),records(b)
  assert len(x)==len(y) and list(map(state,x))==list(map(state,y))
  assert all(re.search(r'drops? 0$',l) for l in y)
  n,diffs=viewdiff(a,b)
  for fn,_ in diffs:
   assert not fn.startswith(('cap-shore','cap-orbit','cap-settle','cap-jump')),fn
   if fn.startswith('flight-ride-'):
    number=int(fn.split('-')[-1].split('.')[0])
    # 4 VBlanks per actual ride update; ease completes by tick 100.
    assert number<25,fn
  # The cap camera maintains an unaltered orbit/control basis. Minimum
  # central horizontal ray clearance from the trunk, including camera end.
  if mode=='orbit':
   orbit=[l for l in y if l.startswith('FLIGHT caporbit')]
   assert len(orbit)==128
   distances=[]
   for line in orbit:
    p=re.search(r'root (-?\d+) (-?\d+) (-?\d+)',line);c=re.search(r'cam (-?\d+) (-?\d+) (-?\d+)',line)
    x,_,z=map(int,p.groups());cx,cy,cz=map(int,c.groups())
    assert cy==-308
    delta=np.array([cx-x,cz-z]);origin=np.array([x+490,z-570])
    k=np.clip(-origin@delta/(delta@delta),0,1);distances.append(float(np.linalg.norm(origin+k*delta)))
   print(fmt,'PASS cap orbit 128 actual yaw records, min trunk center clearance %.1f (trunk radius 280)'%min(distances))
  print(fmt,mode,'PASS',len(y),'exact control records, zero drops;',n,'matched views,',len(diffs),'changed',sum(p for _,p in diffs),'pixels; full ride views after tick 100 exact')
 a=old/'build'/f'full-{fmt}';b=new/'build'/f'full3-{fmt}'
 x,y=[[l for l in lines(p) if l.startswith(('PASS','bird '))] for p in (a,b)]
 assert len(x)==len(y)==246 and sum(l.startswith('PASS') for l in y)==240
 for u,v in zip(x,y):
  if u!=v:
   assert u.startswith('PASS C daylight 600 VBlanks updates 120 max polygons ') and v.startswith('PASS C daylight 600 VBlanks updates 120 max polygons ') and u.endswith('overflow 0') and v.endswith('overflow 0'),(u,v)
   print(fmt,'native timing',u,'->',v)
 n,diffs=viewdiff(a,b)
 assert n==320 and {p for p,_ in diffs}=={'day-red-cap.ppm','day-ride-catch.ppm','day-ride-invite.ppm'}
 print(fmt,'PASS 240 controls, six bird records; three relevant views changed',sum(p for _,p in diffs),'pixels, other 317 exact')
for mode in ('invite-camera3','invite-orbit','full3'):
 a,b=[new/'build'/f'{mode}-{f}' for f in ('exe','cue')]
 n,diffs=viewdiff(a,b);assert not diffs,(mode,diffs)
 print(mode,'EXE/CUE',n,'matched native images, all exact')

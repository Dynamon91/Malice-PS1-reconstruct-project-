from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,ba,mo,mn=map(Path,sys.argv[1:])
src=lambda r:{p.name:p.read_bytes() for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {n for n in a if a[n]!=z[n]}=={'day_exit.h'}
print('PASS only exit ledge exterior face visibility and buried central wall trim; support/texture unchanged')
lines=lambda d,k:[s for s in (d/'trace.log').read_text().splitlines() if s.startswith(k)]
def masks(a):
 r,g,b=a.transpose(2,0,1);hi=lambda x:x>=235;lo=lambda x:x<10
 return [(hi(r)&lo(g)&hi(b)),(hi(r)&lo(g)&lo(b)),(hi(r)&hi(g)&lo(b)),(lo(r)&hi(g)&hi(b)),(hi(r)&(g>=115)&(g<=145)&lo(b))]
def norm(s):
 if s.startswith('BIRDHEAD '):return re.sub(r' bytes \d+',' bytes <render>',s)
 if s.startswith('BIRDHEADPEAK '):q=s.split();q[-2]='<render>';return ' '.join(q)
 return s
for f in ('exe','cue'):
 for mode,num,nchanges,npixels,oldfloor,newfloor in [('full',322,16,50070,0,13594),('camera',120,101,381803,49537,250158)]:
  x=b/'build'/f'full-v269-{f}' if mode=='full' else ba/f'baseline-v270-{f}'
  y=c/'build'/f'full-v270-{f}' if mode=='full' else c/'build'/f'candidate-v270-{f}'
  u=mo/'build'/f'{mode}-v270-exe';v=mn/'build'/f'{mode}-v270-exe'
  names=sorted((x/'build').glob('*.ppm' if mode=='full' else 'birdhead-*.ppm'));assert len(names)==num
  changes=[];pixels=oldtop=newtop=reveal=lost=greens=0
  for p in names:
   q=y/'build'/p.name;aa,zz,uu,vv=[np.array(Image.open(j)) for j in (p,q,u/'build'/p.name,v/'build'/p.name)]
   om=[m&~o for m,o in zip(masks(uu),masks(aa))];nm=[m&~o for m,o in zip(masks(vv),masks(zz))]
   di=np.any(aa!=zz,axis=2);ms=np.logical_or.reduce(om+nm);assert not(di&~ms).any(),p.name
   if di.any():changes.append(p.name);pixels+=int(di.sum())
   oldtop+=om[0].sum();newtop+=nm[0].sum();rev=nm[0]&np.logical_or.reduce(om[1:]);reveal+=rev.sum();lost+=(om[0]&~nm[0]).sum()
   a=zz.astype(int);greens+=(rev&(a[:,:,1]>a[:,:,0]*1.3)&(a[:,:,1]>a[:,:,2]*1.2)).sum()
   if f=='cue':
    if mode=='full':p0=Path(str(p).replace('-cue','-exe'))
    else:p0=ba/'baseline-v270-exe'/'build'/p.name
    assert p.read_bytes()==p0.read_bytes() and q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
  assert len(changes)==nchanges and pixels==npixels and oldtop==oldfloor and newtop==newfloor and reveal==newfloor-oldfloor and lost==0 and greens==reveal
  k=('PASS ','BIRD ','FLY ','FRONTPHASE','LEG ','bird ','head ','exit ','BIRDHEAD ','BIRDHEADPEAK ','NESTCAM ')
  aa=lines(x,k);zz=lines(y,k);assert len(aa)==len(zz) and list(map(norm,aa))==list(map(norm,zz))
  if mode=='camera':assert len(lines(y,'BIRDHEAD '))==1280 and max(int(s.split()[-2])for s in lines(y,'BIRDHEADPEAK '))==107660 and all(int(s.split()[-1])==0 for s in lines(y,'BIRDHEAD '))
  print(f,'PASS',mode,num,'views',len(changes),'changes',pixels,'pixels; top visible',oldtop,'->',newtop,'all added grass formerly hidden by walls, zero loss; route/camera states exact')
 x=b/'build'/f'endurance-v269-{f}';y=c/'build'/f'endurance-v270-{f}';k=('STRESS ','PASS STRESS ');assert lines(x,k)==lines(y,k)
 print(f,'PASS identical endurance trace',lines(y,k)[-1])
print('PASS native upper exit ledge visibility and expanded camera regression')

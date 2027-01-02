from pathlib import Path
from PIL import Image
import numpy as np,re,sys,hashlib
b,c,mo,mn,diag,oldj=map(Path,sys.argv[1:])
src=lambda r:{p.name:p.read_bytes() for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {n for n in a if a[n]!=z[n]}=={'day_birds.h'}
a,z=a['day_birds.h'].decode(),z['day_birds.h'].decode();i='static void bird_nest(';assert a[a.index(i):]==z[z.index(i):]
for k in ('if(camera_eye.z<5430)','if(camera_eye.z>5750)','if(camera_eye.x>2610)'):assert k in z
print('PASS only exterior-facing ledge-side visibility, existing top and support mesh unchanged')
lines=lambda d,k:[s for s in (d/'trace.log').read_text().splitlines() if s.startswith(k)]
def masks(a):
 r,g,b=a.transpose(2,0,1);hi=lambda x:x>=235;lo=lambda x:x<10
 return [(hi(r)&lo(g)&hi(b)),(hi(r)&lo(g)&lo(b)),(hi(r)&hi(g)&lo(b)),(lo(r)&hi(g)&hi(b))]
def norm(s):
 if s.startswith('BIRDHEAD '):return re.sub(r' bytes \d+',' bytes <render>',s)
 if s.startswith('BIRDHEADPEAK '):q=s.split();q[-2]='<render>';return ' '.join(q)
 return s
for f in ('exe','cue'):
 for mode,num,nchanges,npixels,oldfloor,newfloor in [('full',322,14,47613,279,46731),('birdhead',96,92,280731,47248,321431)]:
  x=b/'build'/f'{mode}-v267-{f}';y=c/'build'/f'{mode}-v268-{f}';u=mo/'build'/f'{mode}-v268-exe';v=mn/'build'/f'{mode}-v268-exe'
  names=sorted((x/'build').glob('*.ppm' if mode=='full' else 'birdhead-*.ppm'));assert len(names)==num
  changes=[];pixels=oldtop=newtop=reveal=lost=greens=0
  for p in names:
   q=y/'build'/p.name;aa,zz,uu,vv=[np.array(Image.open(j)) for j in (p,q,u/'build'/p.name,v/'build'/p.name)]
   om=[m&~o for m,o in zip(masks(uu),masks(aa))];nm=[m&~o for m,o in zip(masks(vv),masks(zz))]
   di=np.any(aa!=zz,axis=2);ms=np.logical_or.reduce(om+nm);assert not(di&~ms).any(),p.name
   if di.any():changes.append(p.name);pixels+=int(di.sum())
   oldtop+=om[0].sum();newtop+=nm[0].sum();rev=nm[0]&np.logical_or.reduce(om[1:]);reveal+=rev.sum();lost+=(om[0]&~nm[0]).sum()
   a=zz.astype(int);greens+=(rev&(a[:,:,1]>a[:,:,0]*1.3)&(a[:,:,1]>a[:,:,2]*1.2)).sum()
   if f=='cue':assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
  assert len(changes)==nchanges and pixels==npixels and oldtop==oldfloor and newtop==newfloor and reveal==newfloor-oldfloor and lost==0 and greens==reveal
  k=('PASS ','BIRD ','FLY ','FRONTPHASE','LEG ','bird ','head ','exit ','BIRDHEAD ','BIRDHEADPEAK ')
  aa=lines(x,k);zz=lines(y,k);assert len(aa)==len(zz)==(275 if mode=='full' else 1162) and list(map(norm,aa))==list(map(norm,zz))
  if mode=='birdhead':assert max(int(s.split()[-2])for s in lines(y,'BIRDHEADPEAK '))==109056 and all(int(s.split()[-1])==0 for s in lines(y,'BIRDHEAD '))
  print(f,'PASS',mode,num,'views',len(changes),'changes',pixels,'pixels; top visible',oldtop,'->',newtop,'all added grass formerly hidden by rear wall, zero loss; route/camera states exact')
 x=b/'build'/f'endurance-v267-{f}';y=c/'build'/f'endurance-v268-{f}';k=('STRESS ','PASS STRESS ');assert lines(x,k)==lines(y,k)
 print(f,'PASS identical endurance trace',lines(y,k)[-1])
 x=oldj/f'vertex-v268-{f}';y=diag/f'vertex-v268-{f}';k=('LEGJUMP ','HEADBODY ','LEG WALK ','PASS HEADBODY ')
 assert lines(x,k)==lines(y,k) and len(lines(y,'LEGJUMP '))==3 and len(lines(y,'HEADBODY '))==723
 for s in lines(y,'HEADBODY '):
  q=s.split();assert not sum(map(int,q[q.index('hit')+1:q.index('hit')+4])) and not sum(map(int,q[q.index('body')+1:q.index('body')+4]))
 raw=y/'build/legvertices.bin';assert hashlib.sha256(raw.read_bytes()).hexdigest()=='717e02fe94d28bc50c43720aa303150958e09bf4eee4bf8b0572bc8fe327c201' and raw.read_bytes()==(x/'build/legvertices.bin').read_bytes()
 print(f,'PASS 3 extra key approach jumps, each +1 collision/jump/landing and exact same support, 723 actual actor poses raw identical and zero head/body envelope hits')
print('PASS native ledge visibility and expanded contact regression')

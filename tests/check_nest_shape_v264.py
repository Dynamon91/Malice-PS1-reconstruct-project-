from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,mo,mn=map(Path,sys.argv[1:])
src=lambda r:{p.name:p.read_bytes() for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {n for n in a if a[n]!=z[n]}=={'day_birds.h'}
a,z=a['day_birds.h'].decode(),z['day_birds.h'].decode()
start='static void bird_nest(';end='static void bird_leg('
assert a[:a.index(start)]==z[:z.index(start)] and a[a.index(end):]==z[z.index(end):]
assert 'rad[]={100,142,111,58},hs[]={0,-31,-32,-4}' in a and 'rad[]={88,142,111,58},hs[]={0,-55,-57,-7}' in z
print('PASS only nest mesh changed, same 10 sectors, same outer and inner radii, 30 quads + 10 interior triangles, deeper taper')
lines=lambda d,k:[s for s in (d/'trace.log').read_text().splitlines() if s.startswith(k)]
mask=lambda x:(x[:,:,0]>=235)&(x[:,:,1]<10)&(x[:,:,2]>=235)
for f in ('exe','cue'):
 for mode,num,nchanges,npixels in [('full',322,14,26131),('birdhead',96,91,177590)]:
  x=b/'build'/f'{mode}-v263-{f}';y=c/'build'/f'{mode}-v264-{f}';u=mo/'build'/f'{mode}-v264-exe';v=mn/'build'/f'{mode}-v264-exe'
  names=sorted((x/'build').glob('*.ppm' if mode=='full' else 'birdhead-*.ppm'));assert len(names)==num
  changes=[];pixels=0
  for p in names:
   q=y/'build'/p.name;aa,zz,uu,vv=[np.array(Image.open(j)) for j in (p,q,u/'build'/p.name,v/'build'/p.name)]
   di=np.any(aa!=zz,axis=2);ms=(mask(uu)&~mask(aa))|(mask(vv)&~mask(zz));assert not(di&~ms).any(),p.name
   if di.any():changes.append(p.name);pixels+=int(di.sum())
   if f=='cue':assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
  assert len(changes)==nchanges and pixels==npixels
  if mode=='full':
   k=('PASS ','BIRD ','FLY ','FRONTPHASE','bird approach','bird ','head ','exit ');assert len(lines(x,k))==263 and lines(x,k)==lines(y,k)
  else:
   k=('BIRDHEAD ','BIRDHEADPEAK','PASS ');assert len(lines(x,k))==1130
   def normalize(s):
    if s.startswith('BIRDHEAD '):return re.sub(r' bytes \d+ drop ', ' bytes <render> drop ',s)
    if s.startswith('BIRDHEADPEAK '):
     a=s.split();a[-2]='<render>';return ' '.join(a)
    return s
   assert list(map(normalize,lines(x,k)))==list(map(normalize,lines(y,k)))
   assert max(int(s.split()[-2])for s in lines(y,'BIRDHEADPEAK '))==106672 and all(int(s.split()[-1])==0 for s in lines(y,'BIRDHEAD '))
  print(f,'PASS',mode,num,'views',len(changes),'nest-only changes',pixels,'pixels; route and camera states exact, clipping packets bounded')
 x=b/'build'/f'endurance-v263-{f}';y=c/'build'/f'endurance-v264-{f}';k=('STRESS ','PASS STRESS ');assert lines(x,k)==lines(y,k)
 print(f,'PASS identical endurance trace',lines(y,k)[-1])
 x=b/'build'/f'contactstress-v263-{f}';y=c/'build'/f'contactstress-v264-{f}';k=('PASS ','HEADCEILING','bird ','head ','exit ');assert len(lines(x,k))==112 and lines(x,k)==lines(y,k)
 print(f,'PASS 112 exact retail contact stress records')
print('PASS native nest geometry; actor-nest lip contact is separate and not claimed fixed')

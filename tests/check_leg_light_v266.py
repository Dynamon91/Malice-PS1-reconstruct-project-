from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,mo,mn=map(Path,sys.argv[1:])
src=lambda r:{p.name:p.read_bytes() for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {n for n in a if a[n]!=z[n]}=={'day_birds.h'}
assert 'bird_leg_light(hip,knee,day_bird_profile(lower,15,3),8,0,q)' in z['day_birds.h'].decode()
lines=lambda d,k:[s for s in (d/'trace.log').read_text().splitlines() if s.startswith(k)]
mask=lambda x:(x[:,:,0]>=235)&(x[:,:,1]<10)&(x[:,:,2]>=235)
for f in ('exe','cue'):
 for mode,num,nchanges,npixels in [('full',322,13,9261),('birdhead',96,87,70183)]:
  x=b/'build'/f'{mode}-v265-{f}';y=c/'build'/f'{mode}-v266-{f}';u=mo/'build'/f'{mode}-v266-exe';v=mn/'build'/f'{mode}-v266-exe'
  names=sorted((x/'build').glob('*.ppm' if mode=='full' else 'birdhead-*.ppm'));assert len(names)==num
  changes=[];pixels=0
  for p in names:
   q=y/'build'/p.name;aa,zz,uu,vv=[np.array(Image.open(j)) for j in (p,q,u/'build'/p.name,v/'build'/p.name)]
   di=np.any(aa!=zz,axis=2);ms=(mask(uu)&~mask(aa))|(mask(vv)&~mask(zz));assert not(di&~ms).any(),p.name
   if di.any():changes.append(p.name);pixels+=int(di.sum())
   if f=='cue':assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
  assert len(changes)==nchanges and pixels==npixels
  k=('PASS ','BIRD ','FLY ','FRONTPHASE','bird approach','bird ','head ','exit ')
  aa=lines(x,k);zz=lines(y,k)
  assert len(aa)==len(zz)==(263 if mode=='full' else 118)
  assert [s.replace('226 VBlanks','<timing> VBlanks')for s in aa]==[s.replace('228 VBlanks','<timing> VBlanks')for s in zz]
  assert len(set(lines(x,'NESTSUPPORT ')))==93 and set(lines(x,'NESTSUPPORT '))==set(lines(y,'NESTSUPPORT '))
  if mode=='birdhead':
   aa=lines(x,'BIRDHEAD ');zz=lines(y,'BIRDHEAD ');assert len(aa)==len(zz)==1024
   assert [re.sub(r' bytes \d+', ' bytes <render>',s)for s in aa]==[re.sub(r' bytes \d+', ' bytes <render>',s)for s in zz]
   assert max(int(s.split()[-2])for s in lines(y,'BIRDHEADPEAK '))==107440 and all(int(s.split()[-1])==0 for s in zz)
  print(f,'PASS',mode,num,'views',len(changes),'leg-only changes',pixels,'pixels; route and camera states exact, local timing +2 VBlanks, 93 distinct ground checks exact')
 x=b/'build'/f'endurance-v265-{f}';y=c/'build'/f'endurance-v266-{f}';k=('STRESS ','PASS STRESS ');assert lines(x,k)==lines(y,k)
 print(f,'PASS identical endurance trace',lines(y,k)[-1])
 x=b/'build'/f'contactstress-v265-{f}';y=c/'build'/f'contactstress-v266-{f}';k=('PASS ','HEADCEILING','bird ','head ','exit ');assert [s.replace('226 VBlanks','<timing> VBlanks')for s in lines(x,k)]==[s.replace('228 VBlanks','<timing> VBlanks')for s in lines(y,k)]
 print(f,'PASS existing retail contact stress states exact; no new leg physical solution claimed')
print('PASS native leg lighting and local regression suite')

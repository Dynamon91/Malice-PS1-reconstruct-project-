from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,mo,mn,do,dn=map(Path,sys.argv[1:]);src=lambda r:{p.name:p.read_bytes() for p in (r/'src').iterdir() if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {n for n in a if a[n]!=z[n]}=={'day_scene.h','day_cliff.h'}
lines=lambda d,k:[s for s in (d/'trace.log').read_text().splitlines() if s.startswith(k)]
norm=lambda s:re.sub(r' bytes \d+','',s)
mask=lambda j:(j[:,:,0]>=110)&(j[:,:,1]<=8)&(j[:,:,2]>=110)&(abs(j[:,:,0].astype(int)-j[:,:,2].astype(int))<=8)
for f in ('exe','cue'):
 for mode,n in [('full',320),('cliffpalette',120)]:
  x=b/'build'/f'{mode}-v257-{f}';y=c/'build'/f'{mode}-v258-{f}'
  u=mo/'build'/f'{mode}-v258-exe';v=mn/'build'/f'{mode}-v258-exe'
  names=sorted((x/'build').glob('caporbit-*.ppm' if mode=='cliffpalette' else '*.ppm'));assert len(names)==n
  changes=[];pixels=0;riddle=[]
  for p in names:
   q=y/'build'/p.name;aa,zz,uu,vv=[np.array(Image.open(j)) for j in (p,q,u/'build'/p.name,v/'build'/p.name)]
   di=np.any(aa!=zz,axis=2);support=(mask(uu)&~mask(aa))|(mask(vv)&~mask(zz))
   if p.name in ('day-riddle-pan.ppm','day-riddle-second.ppm','day-riddle-shore.ppm'):
    assert mode=='full';riddle.append(p.name);continue
   assert not(di&~support).any(),p.name
   if di.any():changes.append(p.name);pixels+=int(di.sum())
   if f=='cue':assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
  if mode=='full':
   k=('PASS ','FLY ','FRONTPHASE','BIRD ');assert len(lines(x,k))==250 and lines(x,k)==lines(y,k)
   assert len(changes)==9 and pixels==5187 and len(riddle)==3
  else:
   k='CAPORBIT ';assert len(lines(x,k))==1280 and list(map(norm,lines(x,k)))==list(map(norm,lines(y,k)))
   assert len(changes)==51 and pixels==37765
  print(f,'PASS',mode,n,'views',len(changes),'marker-only changes',pixels,'pixels; timing samples excluded',len(riddle))
 x=b/'build'/f'endurance-v257-{f}';y=c/'build'/f'endurance-v258-{f}';k=('STRESS ','PASS STRESS ');assert lines(x,k)==lines(y,k)
 print(f,'PASS identical endurance trace',lines(y,k)[-1])
 x=b/'build'/'riddlesample-v258-baseline';y=c/'build'/f'riddlesample-v258-{f}'
 k=('RIDDLEPOSE ','RIDDLEEND ');assert lines(x,k)==lines(y,k) and len(lines(x,'RIDDLEPOSE '))==455
 a=sorted((x/'build').glob('riddlepose-*.ppm'));assert len(a)==409 and all(p.read_bytes()==(y/'build'/p.name).read_bytes() for p in a)
 print(f,'PASS 409 identical fixed-elapsed-tick riddle frames, 455 exact states, 1021 VBlanks')
 for tag,d in [('old',do),('new',dn)]:
  t=d/'build'/f'markerprobe2-{f}';assert len(lines(t,'PASS MARKERPROBE '))==1
  body=lines(t,'MARKERBODY ');assert body and all(int(s.split()[6])==int(s.split()[4])-1 for s in body) # trace is previous rendered pose
  vals=[int(s.split()[-1]) for s in body];hits=sum(v>0 for v in vals);total=sum(vals)
  assert (hits,total)==((91,5091) if tag=='old' else (0,0))
  print(f,'PASS',tag,len(body),'rendered poses; conservative body-envelope intersections',hits,total)
 y=c/'build'/f'markerprobe2-{f}';t=dn/'build'/f'markerprobe2-{f}'
 assert len(lines(y,'PASS MARKERPROBE '))==1
 root=lambda s:re.sub(r' frame \d+','',s)
 assert list(map(root,lines(y,'MARKER ')))==list(map(root,lines(t,'MARKER ')))
 print(f,'PASS retail and diagnostic actual root/health/contact states match')
print('PASS native marker model and collision regression suite')

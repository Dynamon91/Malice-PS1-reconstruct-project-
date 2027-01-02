from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,mo,mn,vram=map(Path,sys.argv[1:])
src=lambda r:{p.name:p.read_bytes()for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert z.keys()-a.keys()=={'day_cliff_leaf_rim_texture.h'} and not(a.keys()-z.keys()) and {x for x in a if a[x]!=z[x]}=={'day_cliff.h','day_scene.h'}
lines=lambda d,k:[s for s in(d/'trace.log').read_text().splitlines()if s.startswith(k)]
mag=lambda x:(x[:,:,0]>=245)&(x[:,:,1]<=8)&(x[:,:,2]>=245)
timed={'day-riddle-pan.ppm','day-riddle-second.ppm','day-riddle-shore.ppm'}
norm=lambda s:re.sub(r' bytes \d+','',s)
for f in ('exe','cue'):
 for mode,n in [('full',320),('cliffpalette',120)]:
  x=b/'build'/f'{mode}-v256-{f}' if mode=='cliffpalette' else b/'build'/f'full-v255-{f}'
  y=c/'build'/f'{mode}-v256-{f}';m=mo/'build'/f'{mode}-v256-exe';w=mn/'build'/f'{mode}-v256-exe'
  names=sorted((x/'build').glob('caporbit-*.ppm' if mode=='cliffpalette' else '*.ppm'));assert len(names)==n
  changes=[];pixels=0;phase=[]
  for p in names:
   q=y/'build'/p.name;d,e,u,v=[np.asarray(Image.open(j))for j in (p,q,m/'build'/p.name,w/'build'/p.name)]
   di=np.any(d!=e,axis=2)
   if p.name in timed:
    assert di.any();phase.append(p.name)
   else:
    assert not(di&~((mag(u)&~mag(d))|(mag(v)&~mag(e)))).any(),p.name
    if di.any():changes.append(p.name);pixels+=int(di.sum())
   if f=='cue':assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
  if mode=='full':
   k=('PASS ','FLY ','FRONTPHASE','BIRD ');assert len(lines(x,k))==250 and lines(x,k)==lines(y,k)
   assert set(phase)==timed and len(changes)==10 and pixels==20853
  else:
   k='CAPORBIT ';assert len(lines(x,k))==1280 and list(map(norm,lines(x,k)))==list(map(norm,lines(y,k)))
   assert len(changes)==98 and pixels==193245
  print(f,'PASS',mode,n,'views',len(changes),'local foliage changes',pixels,'pixels; timing samples',len(phase))
 x=b/'build'/f'endurance-v255-{f}';y=c/'build'/f'endurance-v256-{f}';k=('STRESS ','PASS STRESS ');assert lines(x,k)==lines(y,k)
 print(f,'PASS identical endurance trace',lines(y,k)[-1])
 assert lines(vram/'build'/f'vr-v256-{f}','CLIFFRIMVRAM ')==['CLIFFRIMVRAM loads 1 hash 1e2ee878 mismatch 0 adjacent 0']
 print(f,'PASS actual 1024 leaf RGB555 words and 1536 adjacent words exact')
x=b/'build/riddle-v256-exe';y=c/'build/riddle-v256-exe';names=sorted((x/'build').glob('*.ppm'));assert len(names)==409 and all(p.read_bytes()==(y/'build'/p.name).read_bytes()for p in names);assert lines(x,'RIDDLE')==lines(y,'RIDDLE')
def ticks(p):return {s.split()[1]:int(s.split()[3])for s in lines(p,'RIDDLESAMPLE ')}
assert ticks(b/'build/riddlesample-v256-exe')==dict(first=250,second=506,pan=760,shore=950) and ticks(c/'build/riddlesample-v256-exe')==dict(first=250,second=505,pan=761,shore=951)
print('PASS independent real timed riddle 409 images and 455 actual update records exact; three full samples differ one elapsed VBlank')

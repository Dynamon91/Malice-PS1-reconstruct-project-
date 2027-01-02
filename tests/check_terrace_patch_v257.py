from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,m,o,v=map(Path,sys.argv[1:])
src=lambda r:{p.name:p.read_bytes()for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert z.keys()-a.keys()=={'day_terrace_patch_texture.h'} and not(a.keys()-z.keys()) and {x for x in a if a[x]!=z[x]}=={'day_scene.h','day_cliff.h'}
lines=lambda d,k:[s for s in(d/'trace.log').read_text().splitlines()if s.startswith(k)]
mag=lambda x:(x[:,:,0]>=245)&(x[:,:,1]<=8)&(x[:,:,2]>=245)
norm=lambda s:re.sub(r' bytes \d+','',s)
for f in ('exe','cue'):
 for mode,n in [('full',320),('cliffpalette',120)]:
  x=b/'build'/f'{mode}-v256-{f}';y=c/'build'/f'{mode}-v257-{f}';mark=m/'build'/f'{mode}-v257-exe';omit=o/'build'/f'{mode}-v257-exe'
  names=sorted((x/'build').glob('caporbit-*.ppm' if mode=='cliffpalette' else '*.ppm'));assert len(names)==n
  changes=[];pixels=0;actor=0
  for p in names:
   q=y/'build'/p.name;d,e,s,u=[np.array(Image.open(j)) for j in (p,q,mark/'build'/p.name,omit/'build'/p.name)]
   di=np.any(d!=e,axis=2);assert not(di&~(mag(s)&~mag(d))).any(),p.name
   if di.any():
    changes.append(p.name);pixels+=int(di.sum())
    if mode=='full':actor+=int(np.any(d!=u,axis=2).sum())
   if mode=='cliffpalette':actor+=int(np.any(d!=u,axis=2).sum())
   assert not(di&np.any(d!=u,axis=2)).any(),('actor overdraw',p.name)
   if f=='cue':assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
  if mode=='full':
   k=('PASS ','FLY ','FRONTPHASE','BIRD ');assert len(lines(x,k))==250 and lines(x,k)==lines(y,k)
   assert len(changes)==12 and pixels==15444 and actor==25011
   assert not any(n.startswith(('day-model','day-riddle','day-foe')) for n in changes)
  else:
   k='CAPORBIT ';assert len(lines(x,k))==1280 and list(map(norm,lines(x,k)))==list(map(norm,lines(y,k)))==list(map(norm,lines(omit,k)))
   assert len(changes)==87 and pixels==130166 and actor==534295
  print(f,'PASS',mode,n,'views',len(changes),'local patches',pixels,'pixels, actual actor omission mask',actor,'pixels zero overlap')
 x=b/'build'/f'endurance-v256-{f}';y=c/'build'/f'endurance-v257-{f}';k=('STRESS ','PASS STRESS ');assert lines(x,k)==lines(y,k)
 print(f,'PASS identical endurance trace',lines(y,k)[-1])
 assert lines(v/'build'/f'vr-v257-{f}','CLIFFRIMVRAM ')==['CLIFFRIMVRAM loads 1 hash 2f28ee2b mismatch 0 adjacent 0']
 print(f,'PASS actual 2048 patch texels and 4096 adjacent words including boot and leaf rim exact')

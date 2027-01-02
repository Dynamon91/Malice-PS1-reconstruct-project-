from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,marker=map(Path,sys.argv[1:])
src=lambda r:{p.name:p.read_bytes() for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {n for n in a if a[n]!=z[n]}=={'day_scene.h'}
p=a['day_scene.h'].decode();s=z['day_scene.h'].decode()
start=s.index('/* C696–708: the visible skull bank');end=s.index('static void day_skull_ground',start)
assert s[:start]+s[end:]==p.replace(' ground_pass=0;tpage=old;\n}\nstatic Pos skull_pos',' ground_pass=0;tpage=old;day_skull_bank_slopes();\n}\nstatic Pos skull_pos')
print('PASS only local decorative skirt and corner joins added; top geometry, asset and collision unchanged')
lines=lambda d,k:[s for s in (d/'trace.log').read_text(errors='replace').splitlines() if s.startswith(k)]
def mask(a):
 r,g,b=a.transpose(2,0,1).astype(int);return (r>g+8)&(b>g+8)&(r>20)&(b>20)
for f in ('exe','cue'):
 for mode,num in [('full',322),('bank',25)]:
  x=b/'build'/('full-v277-'+f if mode=='full' else f'bank-v277-{f}');y=c/'build'/f'{mode}-v278-{f}';v=marker/'build'/f'{mode}-v278-exe'
  names=sorted((x/'build').glob('*.ppm' if mode=='full' else 'bank-*.ppm'));assert len(names)==num,(mode,len(names))
  changes=[];pixels=0
  for p in names:
   q=y/'build'/p.name;aa,zz,vv=[np.array(Image.open(j)) for j in (p,q,v/'build'/p.name)]
   di=np.any(aa!=zz,axis=2);ms=mask(vv)&~mask(zz);assert not(di&~ms).any(),(p.name,int((di&~ms).sum()))
   if di.any():changes.append(p.name);pixels+=int(di.sum())
   if f=='cue':assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
  k=('PASS ','BIRD ','FLY ','FRONTPHASE','LEG ','bird ','head ','exit ');assert lines(x,k)==lines(y,k)
  if mode=='bank':
   l1,l2=lines(x,'BANK '),lines(y,'BANK ');norm=lambda l:[re.sub(r' bytes \d+',' bytes x',s) for s in l];assert len(l1)==len(l2)==98 and norm(l1)==norm(l2)
   print(f,'PASS 98 actual bank movement records exact except packets, both keys and collision unchanged')
  print(f,'PASS',mode,num,'views',len(changes),'changes',pixels,'pixels isolated to actual new slope marker; route exact')
 x=b/'build'/f'endurance-v277-{f}';y=c/'build'/f'endurance-v278-{f}';k=('STRESS ','PASS STRESS ');assert lines(x,k)==lines(y,k)
 print(f,'PASS identical endurance trace',lines(y,k)[-1])
print('PASS native bank slope geometry and local render regression')

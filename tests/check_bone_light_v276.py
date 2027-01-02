from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,mo,mn=map(Path,sys.argv[1:])
src=lambda r:{p.name:p.read_bytes() for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {n for n in a if a[n]!=z[n]}=={'day_scene.h'}
s,t=a['day_scene.h'].decode(),z['day_scene.h'].decode();i=s.index(' for(int j=0;j<7;j++)for(int i=0;i<8;i++){',s.index('static void day_bone_render'));j=s.index(' if(!(day_keymask&2))',i);i2=t.index(' static const unsigned bone_light[8][8]',t.index('static void day_bone_render'));j2=t.index(' if(!(day_keymask&2))',i2);assert s[:i]==t[:i2] and s[j:]==t[j2:]
print('PASS only bone rendering colour and Gouraud submissions; existing rim geometry, key, and collision unchanged')
lines=lambda d,k:[s for s in (d/'trace.log').read_text(errors='replace').splitlines() if s.startswith(k)]
def mask(a):
 r,g,b=a.transpose(2,0,1).astype(int);return (r>g+8)&(b>g+8)&(r>20)&(b>20)
for f in ('exe','cue'):
 for mode,num in [('full',322),('bone',72)]:
  x=b/'build'/('full-v275-'+f if mode=='full' else f'bone-v276-{f}');y=c/'build'/f'{mode}-v276-{f}';u=mo/'build'/f'{mode}-v276-exe';v=mn/'build'/f'{mode}-v276-exe'
  names=sorted((x/'build').glob('*.ppm' if mode=='full' else 'skull-*.ppm'));assert len(names)==num,(mode,len(names))
  changes=[];pixels=0
  for p in names:
   q=y/'build'/p.name;aa,zz,uu,vv=[np.array(Image.open(j)) for j in (p,q,u/'build'/p.name,v/'build'/p.name)]
   di=np.any(aa!=zz,axis=2);ms=(mask(uu)&~mask(aa))|(mask(vv)&~mask(zz));assert not(di&~ms).any(),(p.name,int((di&~ms).sum()))
   if di.any():changes.append(p.name);pixels+=int(di.sum())
   if f=='cue':assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
  k=('PASS ','BIRD ','FLY ','FRONTPHASE','LEG ','bird ','head ','exit ');assert lines(x,k)==lines(y,k)
  if mode=='bone':
   norm=lambda l:[re.sub(r' bytes \d+',' bytes x',s) for s in l]
   l1,l2=lines(x,'SKULLSTATE '),lines(y,'SKULLSTATE ');assert len(l1)==len(l2)==768 and norm(l1)==norm(l2)
   p1,p2=lines(x,'SKULLPEAK '),lines(y,'SKULLPEAK ');assert len(p1)==len(p2)==6
   assert [s.split()[-1] for s in p1]==[s.split()[-1] for s in p2]
   print(f,'PASS 768 actual orbital records exact except render packet byte count; peaks', [int(s.split()[-2]) for s in p1], '->', [int(s.split()[-2]) for s in p2], 'timing exact')
  print(f,'PASS',mode,num,'views',len(changes),'changes',pixels,'pixels isolated to actual bone markers; unchanged route')
 x=b/'build'/f'endurance-v275-{f}';y=c/'build'/f'endurance-v276-{f}';k=('STRESS ','PASS STRESS ');assert lines(x,k)==lines(y,k)
 print(f,'PASS identical endurance trace',lines(y,k)[-1])
print('PASS native bone Gouraud material and local render regression')

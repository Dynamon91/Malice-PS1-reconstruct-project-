from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,mo,mn=map(Path,sys.argv[1:])
src=lambda r:{p.name:p.read_bytes() for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {n for n in a if a[n]!=z[n]}=={'day_combat.h'}
p=a['day_combat.h'].decode();s=z['day_combat.h'].decode()
t=p.replace('static const unsigned cols[8]={0xf2e5ad,0xd4dcb3,0xacc4a5,0xd79347,0xb9cbb7,0xcc8742,0xd5a45b,0xe5e2a8};','''/* C718–719: warm ochre rear facets visible when the opponent
 * turns; retain C716–717 pale sockets/front and blue rim. The cause
 * of the visible color change (material/light) is not established. */
 static const unsigned cols[8]={0xf2e5ad,0xd4dcb3,0xacc4a5,0xb76a13,0x9e500d,0xa8580d,0xcf8b2b,0xe5e2a8};''').replace('static const unsigned flanks[4]={0xb99562,0xe9bc70,0xbdd3bd,0xebe2ad};','static const unsigned flanks[4]={0x9d550e,0xd58420,0xbdd3bd,0xebe2ad};').replace('0x8e613b);\n foe_tri(ring[0][0],ring[0][2],ring[0][3],0x8e613b);','0x8c4a16);\n foe_tri(ring[0][0],ring[0][2],ring[0][3],0x8c4a16);')
assert t==s
print('PASS only rear shell, mallet reverse and two flanks color changes; geometry, pale cross, face and combat exact')
lines=lambda d,k:[s for s in (d/'trace.log').read_text(errors='replace').splitlines() if s.startswith(k)]
def mask(a):
 r,g,b=a.transpose(2,0,1).astype(int);return (r>g+8)&(b>g+8)&(r>20)&(b>20)
for f in ('exe','cue'):
 for mode,num in [('full',322),('foe',40)]:
  x=b/'build'/('full-v280-'+f if mode=='full' else f'foe-v281-{f}');y=c/'build'/f'{mode}-v281-{f}';u=mo/'build'/f'{mode}-v281-exe';v=mn/'build'/f'{mode}-v281-exe'
  names=sorted((x/'build').glob('*.ppm' if mode=='full' else 'foeturn-*.ppm'));assert len(names)==num,(mode,len(names))
  changes=[];pixels=0
  for p in names:
   q=y/'build'/p.name;aa,zz,uu,vv=[np.array(Image.open(j)) for j in (p,q,u/'build'/p.name,v/'build'/p.name)]
   di=np.any(aa!=zz,axis=2);ms=(mask(uu)&~mask(aa))|(mask(vv)&~mask(zz));assert not(di&~ms).any(),(p.name,int((di&~ms).sum()))
   if di.any():changes.append(p.name);pixels+=int(di.sum())
   if f=='cue':assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
  k=('PASS ','BIRD ','FLY ','FRONTPHASE','LEG ','bird ','head ','exit ');assert lines(x,k)==lines(y,k)
  if mode=='foe':
   l1,l2=lines(x,'FOETURN '),lines(y,'FOETURN ');assert len(l1)==len(l2)==256 and l1==l2
   p1,p2=lines(x,'FOETURNPEAK '),lines(y,'FOETURNPEAK ');assert len(p1)==len(p2)==2 and p1==p2
   print(f,'PASS 256 actual camera and combat records exact including render packet bytes',p1)
  print(f,'PASS',mode,num,'views',len(changes),'changes',pixels,'pixels isolated to actual warm material markers; route exact')
 x=b/'build'/f'endurance-v280-{f}';y=c/'build'/f'endurance-v281-{f}';k=('STRESS ','PASS STRESS ');assert lines(x,k)==lines(y,k)
 print(f,'PASS identical endurance trace',lines(y,k)[-1])
print('PASS native foe material and local render regression')

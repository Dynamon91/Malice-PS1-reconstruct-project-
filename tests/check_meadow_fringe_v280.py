from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,marker,bo,co=map(Path,sys.argv[1:])
src=lambda r:{p.name:p.read_bytes() for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert set(z)-set(a)=={'day_later_meadow_fringe.h'} and not(set(a)-set(z)) and {n for n in a if a[n]!=z[n]}=={'day_scene.h'}
p=a['day_scene.h'].decode();s=z['day_scene.h'].decode()
start=s.index('/* Low serrated rim around the observed pale patches.');end=s.index('static void day_late_leaf_clump',start)
assert s[:start]+s[end:]==p.replace('  day_late_leaf_clump(815,4150,80,31);','  day_meadow_fringe_draw();\n  day_late_leaf_clump(815,4150,80,31);')
rows=[list(map(int,k.split(','))) for k in re.findall(r'\{(-?\d+(?:,-?\d+){12})\}',z['day_later_meadow_fringe.h'].decode())];assert rows and all(len(k)==13 for k in rows)
verts=np.array([k[1:] for k in rows]).reshape(-1,3)
assert np.all((verts[:,0]>=710)&(verts[:,0]<=1460)&(verts[:,2]>=3980)&(verts[:,2]<=4460)&(verts[:,1]>=-18)&(verts[:,1]<=0))
a,bp,m,tip=verts.reshape(-1,4,3).transpose(1,0,2);assert all(np.linalg.norm(np.cross(m-a,tip-a),axis=1)>0) and all(np.linalg.norm(np.cross(tip-bp,m-bp),axis=1)>0)
print('PASS',len(rows),'folded blades',2*len(rows),'triangles inside established support; y',int(verts[:,1].min()),'..',int(verts[:,1].max()),'; no collision or terrain change')
lines=lambda d,k:[s for s in (d/'trace.log').read_text(errors='replace').splitlines() if s.startswith(k)]
def mask(a):
 r,g,b=a.transpose(2,0,1).astype(int);return (r>g+8)&(b>g+8)&(r>20)&(b>20)
norm=lambda l:[re.sub(r' bytes \d+',' bytes x',s) for s in l]
for f in ('exe','cue'):
 for mode,num in [('full',322),('bank',25)]:
  x=b/'build'/('full-v279-'+f if mode=='full' else f'bank-v279-{f}');y=c/'build'/f'{mode}-v280-{f}';v=marker/'build'/f'{mode}-v280-exe'
  names=sorted((x/'build').glob('*.ppm' if mode=='full' else 'bank-*.ppm'));assert len(names)==num,(mode,len(names))
  changes=[];pixels=0;visible=0
  for p in names:
   q=y/'build'/p.name;aa,zz,vv=[np.array(Image.open(j)) for j in (p,q,v/'build'/p.name)]
   di=np.any(aa!=zz,axis=2);ms=mask(vv)&~mask(zz);assert not(di&~ms).any(),(p.name,int((di&~ms).sum()))
   if di.any():changes.append(p.name);pixels+=int(di.sum())
   if f=='cue':assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
   if mode=='bank':
    oo,nn=[np.array(Image.open(j/'build'/p.name)) for j in (bo/'build/bank-v280-exe',co/'build/bank-v280-exe')];am=np.any(aa!=oo,axis=2);bm=np.any(zz!=nn,axis=2);assert np.array_equal(am,bm) and not(di&am).any(),p.name;visible+=int(am.sum())
  k=('PASS ','BIRD ','FLY ','FRONTPHASE','LEG ','bird ','head ','exit ');assert lines(x,k)==lines(y,k)
  if mode=='bank':
   l1,l2=lines(x,'BANK '),lines(y,'BANK ');assert len(l1)==len(l2)==98 and norm(l1)==norm(l2)==norm(lines(bo/'build/bank-v280-exe','BANK '))==norm(lines(co/'build/bank-v280-exe','BANK '))
   print(f,'PASS 98 actual movement records exact except packets; actual independent actor omission',visible,'visible actor pixels exact, no occlusion')
  print(f,'PASS',mode,num,'views',len(changes),'changes',pixels,'pixels isolated to actual fringe marker; route exact')
 x=b/'build'/f'endurance-v279-{f}';y=c/'build'/f'endurance-v280-{f}';k=('STRESS ','PASS STRESS ');assert lines(x,k)==lines(y,k)
 print(f,'PASS identical endurance trace',lines(y,k)[-1])
print('PASS native meadow fringe geometry, actor visibility and local render regression')

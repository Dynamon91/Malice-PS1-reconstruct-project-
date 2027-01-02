from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,mo,mn,bd,cd=map(Path,sys.argv[1:]);src=lambda r:{p.name:p.read_bytes()for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert z.keys()-a.keys()=={'escort_root_clearance.h'} and not(a.keys()-z.keys()) and {x for x in a if a[x]!=z[x]}=={'escort_scene.h'}
p=re.compile(r'ROOTBODY (\w+) (\d+) frame (\d+) root (-?\d+) (-?\d+) (-?\d+) poseframe (\d+) verts (\d+) inside (\d+)')
lines=lambda d,k:[s for s in(d/'trace.log').read_text().splitlines()if s.startswith(k)]
def parse(path):return [(m[1],*map(int,m.groups()[1:]))for s in path.read_text().splitlines() if(m:=p.fullmatch(s))]
norm=lambda l:re.sub(r' (?:polys|max polygons) ?\d+','',l)
for f in ('exe','cue'):
 for old,new,n in [('root-v250','root-v251',34),('full-v250','full-v251',320)]:
  x=b/'build'/f'{old}-{f}';y=c/'build'/f'{new}-{f}';u=mo/'build'/f'{new}-exe';w=mn/'build'/f'{new}-exe'
  names=sorted((x/'build').glob('*.ppm'));assert len(names)==n;changed=[];pixels=0
  for v in names:
   nfile=y/'build'/v.name;d,e,m1,m2=[np.asarray(Image.open(q))for q in(v,nfile,u/'build'/v.name,w/'build'/v.name)]
   mag=lambda a:(a[:,:,0]>=247)&(a[:,:,1]<=8)&(a[:,:,2]>=247)
   diff=np.any(d!=e,axis=2);assert not(diff&~((mag(m1)&~mag(d))|(mag(m2)&~mag(e)))).any(),v.name
   if diff.any():changed.append(v.name);pixels+=int(diff.sum())
   if f=='cue':assert v.read_bytes()==Path(str(v).replace('-cue','-exe')).read_bytes() and nfile.read_bytes()==Path(str(nfile).replace('-cue','-exe')).read_bytes()
  if new.startswith('root'):
   k=('ESCORTACTOR ','PASS ESCORTACTOR');assert len(lines(x,k))==25 and list(map(norm,lines(x,k)))==list(map(norm,lines(y,k)))
  else:
   k=('PASS ','FLY ','FRONTPHASE','BIRD ');assert len(lines(x,k))==250 and lines(x,k)==lines(y,k)
  print(f,'PASS',new,len(names),'views',len(changed),'changed',pixels,'pixels isolated to actual root markers')
 x=bd/'build'/f'probe-v251-{f}';y=cd/'build'/f'probe-v251-{f}';r=c/'build'/f'probe-v251-{f}'
 a,z=parse(x/'trace.log'),parse(y/'trace.log');assert len(a)==len(z)==675 and sum(t[8]>0 for t in a)==286 and all(t[8]==0 for t in z)
 assert lines(y,'ROOT ')==lines(r,'ROOT ');g=parse(cd/'build'/f'grid-v251-{f}/trace.log');assert len(g)==804 and all(t[8]==0 for t in g)
 print(f,'PASS actual root body collisions 286/675 -> 0/675, 804 further grid states zero, retail/diagnostic root states exact')
 x=b/'build'/f'endurance-v250-{f}';y=c/'build'/f'endurance-v251-{f}';k=('STRESS ','PASS STRESS ');aa,zz=lines(x,k),lines(y,k)
 assert len(aa)==len(zz)==30
 for l,r in zip(aa,zz):
  if l.startswith(('STRESS exit 5 area 13 ','STRESS exit 8 area 13 ')):assert r.startswith(l.split(' root ')[0]+' root ') and 'hp 5' in r and r.endswith('overflow 0 drops 0')
  elif l.startswith('PASS STRESS '):assert r==l.replace('61059 requested VBlanks','61118 requested VBlanks')
  else:assert l==r
 print(f,'PASS endurance outside repaired area 13 exact, 59 extra VBlanks, no errors',zz[-1])

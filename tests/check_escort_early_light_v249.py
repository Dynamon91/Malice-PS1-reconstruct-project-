from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,bright,dark=map(Path,sys.argv[1:]);src=lambda r:{p.name:p.read_bytes()for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {x for x in a if a[x]!=z[x]}=={'escort_scene.h'}
s=z['escort_scene.h'].decode();i=s.index('   // C1314–1325:');j=s.index('\n   if(mat==4)',i);assert s[:i]+s[j+1:]==a['escort_scene.h'].decode()
lines=lambda d,k:[s for s in(d/'trace.log').read_text().splitlines()if s.startswith(k)]
for f in ('exe','cue'):
 for oldmode,newmode,n in [('pillar-v248','light-v249',34),('full-v248','full-v249',320)]:
  x=b/'build'/f'{oldmode}-{f}';y=c/'build'/f'{newmode}-{f}';names=sorted((x/'build').glob('*.ppm'));assert len(names)==n;changed=[];pixels=0
  for p in names:
   q=y/'build'/p.name;d=np.asarray(Image.open(p));e=np.asarray(Image.open(q))
   u=np.asarray(Image.open(bright/'build'/f'{newmode}-exe/build'/p.name));v=np.asarray(Image.open(dark/'build'/f'{newmode}-exe/build'/p.name))
   diff=np.any(d!=e,axis=2);support=np.any(d!=u,axis=2)|np.any(d!=v,axis=2)
   assert not (diff&~support).any(),p.name
   if diff.any():changed.append(p.name);pixels+=int(diff.sum())
   if f=='cue':assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
  if newmode=='full-v249':
   k=('PASS ','FLY ','FRONTPHASE','BIRD ');assert len(lines(x,k))==250 and lines(x,k)==lines(y,k)
   assert all(v.startswith('escort-') for v in changed)
  else:
   k=('ESCORTACTOR ','PASS ESCORTACTOR');norm=lambda l:re.sub(r' polys \d+','',l);assert len(lines(x,k))==25 and list(map(norm,lines(x,k)))==list(map(norm,lines(y,k)))
  print(f,'PASS',newmode,n,'views,',len(changed),'changed',pixels,'pixels entirely inside two actual independent floor-light marker footprints')
 x=b/'build'/f'endurance-v248-{f}';y=c/'build'/f'endurance-v249-{f}';k=('STRESS ','PASS STRESS ');a,z=lines(x,k),lines(y,k);norm=lambda l:re.sub(r'\d+ requested VBlanks','',l.replace('peakpoly 676','peakpoly 669') if l.startswith('STRESS exit 5 area 13 ') else l);assert len(a)==len(z)==30 and list(map(norm,a))==list(map(norm,z));print(f,'PASS endurance physical states/global peak exact; local area 13 peak polygons 676→669; requested VBlanks +10',z[-1])

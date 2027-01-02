from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,mo,mn,old,new=map(Path,sys.argv[1:])
src=lambda r:{p.name:p.read_bytes()for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {x for x in a if a[x]!=z[x]}=={'escort_scene.h'}
lines=lambda d,k:[s for s in(d/'trace.log').read_text().splitlines()if s.startswith(k)]
norm=lambda s:re.sub(r' (?:polys|max polygons) ?\d+','',s)
mag=lambda x:(x[:,:,0]>=245)&(x[:,:,1]<=8)&(x[:,:,2]>=245)
for f in ('exe','cue'):
 for mode,n in [('root',34),('full',320)]:
  x=b/'build'/f'{mode}-v254-{f}';y=c/'build'/f'{mode}-v255-{f}';m=mo/'build'/f'{mode}-v255-exe';w=mn/'build'/f'{mode}-v255-exe'
  names=sorted((x/'build').glob('*.ppm'));assert len(names)==n;changed=0;pixels=0
  for p in names:
   q=y/'build'/p.name;d,e,u,v=[np.asarray(Image.open(j))for j in (p,q,m/'build'/p.name,w/'build'/p.name)]
   di=np.any(d!=e,axis=2);assert not(di&~((mag(u)&~mag(d))|(mag(v)&~mag(e)))).any(),p.name
   changed+=bool(di.any());pixels+=int(di.sum())
   if f=='cue':assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
  if mode=='root':
   k=('ESCORTACTOR ','PASS ESCORTACTOR');assert len(lines(x,k))==25 and list(map(norm,lines(x,k)))==list(map(norm,lines(y,k))) and changed==34 and pixels==706133
  else:
   k=('PASS ','FLY ','FRONTPHASE','BIRD ');assert len(lines(x,k))==250 and lines(x,k)==lines(y,k) and changed==12 and pixels==199295
  print(f,'PASS',mode,n,'views',changed,'changed',pixels,'pixels isolated to actual old/new pillar markers')
 x=old/'build'/f'column5-v255-{f}';y=new/'build'/f'column5-v255-{f}';r=c/'build'/f'column5-v255-{f}'
 a,z=lines(x,'COLUMNBODY '),lines(y,'COLUMNBODY ');assert len(a)==348 and len(z)==285
 fixed=lambda rows:[r for r in rows if any(x in r.split()[1] for x in ('-walk','-jump','-land'))]
 af,zf=fixed(a),fixed(z);assert len(af)==len(zf)==264
 assert sum(int(s.split()[-1])>0 for s in af)==223 and all(int(s.split()[-1])==0 for s in z)
 assert sum(int(s.split()[-1])>0 for s in a)==258
 assert lines(y,'COLUMN ')==lines(r,'COLUMN ');assert len(lines(y,'COLUMNCLEAR '))==3
 print(f,'PASS actual 264 fixed approach/jump/land poses 223 -> 0; all 285 new poses clear; three center retreats; retail/diagnostic states exact')
 x=b/'build'/f'endurance-v254-{f}';y=c/'build'/f'endurance-v255-{f}';k=('STRESS ','PASS STRESS ');aa,zz=lines(x,k),lines(y,k)
 assert len(aa)==len(zz)==30
 for l,r in zip(aa,zz):
  if l.startswith('STRESS exit 5 area 13 '):assert r==l.replace('peakbytes 59768','peakbytes 60792')
  elif l.startswith('STRESS exit 8 area 13 '):assert r==l.replace('peakbytes 55876','peakbytes 57156')
  elif l.startswith('PASS STRESS '):assert r==l.replace('61130 requested VBlanks','61179 requested VBlanks')
  else:assert l==r
 print(f,'PASS all endurance gameplay states exact; 49 extra VBlanks, area13 packet peaks increased locally; no errors',zz[-1])

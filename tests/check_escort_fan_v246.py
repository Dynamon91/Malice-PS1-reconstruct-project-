from pathlib import Path
from PIL import Image
import numpy as np,re,sys,math
b,c,oldmark,newmark=map(Path,sys.argv[1:]);src=lambda r:{p.name:p.read_bytes()for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {x for x in a if a[x]!=z[x]}=={'escort_scene.h'}
s=z['escort_scene.h'].decode()
def arr(name,count):
 m=re.search(r'\b'+name+r'\['+str(count)+r'\]=\{([^}]+)\}',s);assert m
 return [int(x)for x in m[1].split(',')]
rad=arr('rad',13);tan=arr('tan',13);fc=arr('fc',3);fs=arr('fs',3)
points=[((u*cs>>12)+(v*sn>>12),(v*cs>>12)-(u*sn>>12))for cs,sn in zip(fc,fs) for u,v in zip(tan,rad)]
sc=arr('sc',3);ss=arr('ss',3)
for cs,sn in zip(sc,ss):
 points += [(7*sn>>12,7*cs>>12),((60*sn>>12)+(13*cs>>12),(60*cs>>12)-(13*sn>>12)),(78*sn>>12,78*cs>>12),((60*sn>>12)-(13*cs>>12),(60*cs>>12)+(13*sn>>12))]
maxaxis=max(abs(v)for p in points for v in p);assert maxaxis==93 and 162+maxaxis<260 and 4340-maxaxis>=4240 and 5050+maxaxis<=5150
print('PASS independent reconstructed follower horizontal extent',maxaxis,'radial extent',round(max(math.hypot(*p) for p in points),2),'within existing corridor clearance')
lines=lambda d,k:[s for s in(d/'trace.log').read_text().splitlines()if s.startswith(k)]
norm=lambda l:re.sub(r' (?:polys|max polygons) ?\d+','',l)
for f in ('exe','cue'):
 for old,new,n in [('fan-v246','fan-v246',None),('full-v245','full-v246',320),('body-v245','body-v246',24)]:
  x=b/'build'/f'{old}-{f}';y=c/'build'/f'{new}-{f}';mo=oldmark/'build'/f'{new}-exe';mn=newmark/'build'/f'{new}-exe'
  names=sorted((x/'build').glob('*.ppm'));assert n is None or len(names)==n;changed=[];pixels=0
  for p in names:
   v=y/'build'/p.name;d=np.asarray(Image.open(p));e=np.asarray(Image.open(v));u=np.asarray(Image.open(mo/'build'/p.name));w=np.asarray(Image.open(mn/'build'/p.name))
   diff=np.any(d!=e,axis=2)
   mag=lambda a:(a[:,:,0]>=247)&(a[:,:,1]<=8)&(a[:,:,2]>=247)
   support=(mag(u)&~mag(d))|(mag(w)&~mag(e))
   assert not(diff&~support).any(),p.name
   if diff.any():changed.append(p.name);pixels+=int(diff.sum())
   if f=='cue':assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and v.read_bytes()==Path(str(v).replace('-cue','-exe')).read_bytes()
  if new=='fan-v246':
   k=('ESCORTACTOR ','PASS ESCORTACTOR');assert len(lines(x,k))==25 and list(map(norm,lines(x,k)))==list(map(norm,lines(y,k)))
  if new=='full-v246':
   k=('PASS ','FLY ','FRONTPHASE','BIRD ');assert len(lines(x,k))==250 and lines(x,k)==lines(y,k);assert all(v.startswith('escort-')for v in changed)
  if new=='body-v246':
   k='NPCWALL ';assert len(lines(x,k))==963 and lines(x,k)==lines(y,k)
   for v in lines(y,k):
    m=re.search(r'npc (-?\d+) (-?\d+) ',v);assert m
    xx,zz=map(int,m.groups())
    if 4340-maxaxis<=zz<=5050+maxaxis:assert abs(xx)+maxaxis<260
  print(f,'PASS',new,len(names),'views,',len(changed),'changed',pixels,'pixels, actual independent magenta marker footprints isolate the follower')
 x=b/'build'/f'endurance-v245-{f}';y=c/'build'/f'endurance-v246-{f}';k=('STRESS ','PASS STRESS ');a,z=lines(x,k),lines(y,k);assert len(a)==len(z)==30
 normstress=lambda l:re.sub(r'peakbytes \d+|peakpoly \d+|\d+ requested VBlanks|maxpoly \d+','',l);assert list(map(normstress,a))==list(map(normstress,z))
 print(f,'PASS endurance physical states exact',z[-1])

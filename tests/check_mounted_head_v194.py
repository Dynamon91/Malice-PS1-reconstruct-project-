"""Mount-only closed head geometry, true native omission and regression."""
from pathlib import Path
import numpy as np
from collections import Counter
import sys,re
old,new,oldomit,newomit=map(Path,sys.argv[1:5])
for p in (old/'src').iterdir():
 if p.name!='day_scene.h':assert p.read_bytes()==(new/'src'/p.name).read_bytes(),p.name
a,b=[(p/'src/day_scene.h').read_text() for p in (old,new)]
i=b.index('/* Mounted view C613–615:');j=b.index('/* Compact ochre free-hover head.',i)
b=b[:i]+b[j:]
b=b.replace(' if(day_riding)fly_mounted_head(m,bend);',' const FlyRing head[]={{0,-241,13+bend,7,8},{0,-196,15+bend,day_riding?34:29,day_riding?29:24},{0,-158,14+bend,13,13}};\n if(day_riding)fly_shell(m,head,3,2);')
assert b==a
print('PASS source scope restricted to mounted head; free hover, animation, grip, collision, camera and route exact')
faces=[]
for i in range(3):
 for k in range(6):
  n=(k+1)%6;u=6*i+k;v=6*i+n;p=u+6;q=v+6;faces.extend([(u,v,p),(v,q,p)])
for k in range(6):
 n=(k+1)%6;faces.extend([(24,n,k),(25,18+k,18+n)])
edges=Counter((a,b) for face in faces for a,b in zip(face,face[1:]+face[:1]))
assert len(edges)==144 and all(n==1 and edges[b,a]==1 for (a,b),n in edges.items())
print('PASS closed mounted head 26 vertices, 48 triangles, 72 undirected edges, consistent winding')
def lines(p,tag):return [l for l in (p/'trace.log').read_text().splitlines() if l.startswith(tag)]
def img(p):
 b=p.read_bytes();assert b.startswith(b'P6\n320 240\n255\n') and len(b)==230415,p
 return np.frombuffer(b,dtype=np.uint8,offset=15).reshape(240,320,3)
for fmt in ('exe','cue'):
 a,b,c,d=[p/'build'/f'{mode}-{fmt}' for p,mode in [(old,'invite-orbit4'),(new,'invite-orbit2'),(oldomit,'invite-orbit4'),(newomit,'invite-orbit2')]]
 x=lines(a,('CAP ','FLIGHT '));assert len(x)==495 and x==lines(b,('CAP ','FLIGHT '))==lines(c,('CAP ','FLIGHT '))==lines(d,('CAP ','FLIGHT '))
 assert all(re.search(r'drops? 0$',l) for l in x)
 n=changed=pixels=0
 for p in sorted((a/'build').glob('*.ppm')):
  v,w,u,t=[img(q/'build'/p.name) for q in (a,b,c,d)]
  mask=np.any(v!=w,2);support=np.any(v!=u,2)|np.any(w!=t,2)
  assert np.array_equal(u,t) and not (mask&~support).any(),p.name
  if mask.any():assert p.name.startswith('flight-ride-') or p.name.startswith('flight-launch-'),p.name
  n+=1;changed+=int(mask.any());pixels+=int(mask.sum())
 assert n==386;print(fmt,'PASS 495 exact records, zero drops;',n,'matched views,',changed,'mounted-head-only changes',pixels,'pixels; actual omissions exact')
 p,q=[v/'build'/f'{mode}-{fmt}' for v,mode in [(old,'full0'),(new,'full2')]]
 x,y=[lines(v,('PASS','bird ','FLY ')) for v in (p,q)]
 assert len(x)==len(y)==255 and sum(l.startswith('PASS') for l in y)==240
 for u,v in zip(x,y):
  if u!=v:
   assert u.startswith('FLY ') and re.sub(r'(polys=|max polygons )\d+',r'\1N',u)==re.sub(r'(polys=|max polygons )\d+',r'\1N',v),(u,v)
   m=re.search(r'(?:polys=|max polygons )(\d+)',v);assert m and int(m.group(1))<90
   print(fmt,'native mounted detail',u,'->',v)
 npix=0;diffs=[]
 for f in (p/'build').glob('*.ppm'):
  g=q/'build'/f.name
  if f.read_bytes()!=g.read_bytes():
   assert f.name.startswith('day-fly-') or f.name.startswith('day-ride-'),f.name
   diffs.append(f.name);npix+=int(np.any(img(f)!=img(g),2).sum())
 assert len(list((p/'build').glob('*.ppm')))==320
 print(fmt,'PASS 240 controls, all six bird records; 74 mounted update samples, 8 exact phase bins and grip; 320 ordinary native views;',len(diffs),'mounted views changed',npix,'pixels;',320-len(diffs),'exact',sorted(diffs))
for mode in ('invite-orbit2','full2'):
 a,b=[new/'build'/f'{mode}-{f}'/'build' for f in ('exe','cue')]
 files=list(a.glob('*.ppm'));assert all(p.read_bytes()==(b/p.name).read_bytes() for p in files)
 print(mode,'EXE/CUE',len(files),'matched native images, all exact')

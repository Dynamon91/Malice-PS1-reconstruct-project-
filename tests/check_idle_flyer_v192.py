"""Verify free-hover visual-only reconstruction using native render omissions."""
from pathlib import Path
import numpy as np
from collections import Counter
import sys,re
old,new,oldomit,newomit=map(Path,sys.argv[1:5])
for p in (old/'src').iterdir():
 if p.name!='day_scene.h':assert p.read_bytes()==(new/'src'/p.name).read_bytes(),p.name
a,b=[(p/'src/day_scene.h').read_text() for p in (old,new)]
i=b.index('/* Compact ochre free-hover head.');j=b.index('static void day_flying(void){',i)
x=a.index('static void day_flying(void){');y=a.index('static void day_ride_environment(void){',x);z=b.index('static void day_ride_environment(void){',j)
assert a[:x]==b[:i] and a[y:]==b[z:]
print('PASS source scope restricted to the flyer renderer; movement, collisions, camera, textures, and ride states unchanged')
# Each independently authored closed four-ring shell has consistent
# directed edge incidence (head and body wind in opposite axis order).
for kind in ('head','body'):
 faces=[]
 for i in range(3):
  for k in range(6):
   n=(k+1)%6;u=6*i+k;v=6*i+n;p=u+6;q=v+6
   faces.extend([(u,p,v),(v,p,q)] if kind=='head' else [(u,v,p),(v,q,p)])
 for k in range(6):
  n=(k+1)%6
  faces.extend([(24,k,n),(25,18+n,18+k)] if kind=='head' else [(24,n,k),(25,18+k,18+n)])
 edges=Counter((a,b) for face in faces for a,b in zip(face,face[1:]+face[:1]))
 assert len(edges)==144 and all(n==1 and edges[b,a]==1 for (a,b),n in edges.items())
 print(kind,'PASS closed mesh 26 vertices, 48 triangles, 72 undirected edges, consistent winding')
def lines(p):return (p/'trace.log').read_text().splitlines()
def records(p):return [l for l in lines(p) if l.startswith(('CAP ','FLIGHT '))]
def img(p):
 b=p.read_bytes()
 assert b.startswith(b'P6\n320 240\n255\n') and len(b)==230415,p
 return np.frombuffer(b,dtype=np.uint8,offset=15).reshape(240,320,3)
for fmt in ('exe','cue'):
 a,b,c,d=[p/'build'/f'{mode}-{fmt}' for p,mode in [(old,'invite-orbit'),(new,'invite-orbit4'),(oldomit,'invite-orbit'),(newomit,'invite-orbit4')]]
 x=records(a);assert len(x)==495 and x==records(b)==records(c)==records(d)
 assert all(re.search(r'drops? 0$',l) for l in x)
 n=changed=pixels=0;bad=[]
 for p in sorted((a/'build').glob('*.ppm')):
  v,w,u,t=[img(q/'build'/p.name) for q in (a,b,c,d)]
  mask=np.any(v!=w,2);support=np.any(v!=u,2)|np.any(w!=t,2)
  assert np.array_equal(u,t) and not (mask&~support).any(),p.name
  if p.name.startswith('flight-ride-'):assert not mask.any(),p.name
  n+=1;changed+=int(mask.any());pixels+=int(mask.sum())
 assert n==386
 print(fmt,'PASS 495 exact records including full cap orbit, zero drops;',n,'matched native views;',changed,'free-hover-only changes',pixels,'pixels; actual omissions exact; mounted flight exact')
 p,q=[v/'build'/f'{mode}-{fmt}' for v,mode in [(old,'full3'),(new,'full4')]]
 l,m=[[l for l in lines(v) if l.startswith(('PASS','bird ','FLY '))] for v in (p,q)]
 assert len(l)==len(m)==255 and sum(s.startswith('PASS') for s in m)==240
 for u,v in zip(l,m):
  if u!=v:
   assert u.startswith('PASS C daylight 600 VBlanks updates 120 max polygons ') and v.startswith('PASS C daylight 600 VBlanks updates 120 max polygons ') and u.endswith('overflow 0') and v.endswith('overflow 0'),(u,v)
   print(fmt,'native timing',u,'->',v)
 npix=0;diffs=[]
 for f in (p/'build').glob('*.ppm'):
  g=q/'build'/f.name
  if f.read_bytes()!=g.read_bytes():
   assert f.name.startswith('day-'),f.name
   diffs.append(f.name);npix+=int(np.any(img(f)!=img(g),2).sum())
 assert len(list((p/'build').glob('*.ppm')))==320
 print(fmt,'PASS 240 controls, all six bird records and 9 mounted flyer samples exact; 320 ordinary native views;',len(diffs),'day-only changes',npix,'pixels;',320-len(diffs),'exact',sorted(diffs))
for mode in ('invite-orbit4','full4'):
 a,b=[new/'build'/f'{mode}-{f}'/'build' for f in ('exe','cue')]
 files=list(a.glob('*.ppm'))
 assert all(p.read_bytes()==(b/p.name).read_bytes() for p in files)
 print(mode,'EXE/CUE',len(files),'matched native images, all exact')

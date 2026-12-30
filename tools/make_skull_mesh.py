"""Generate independent faceted skull front with real polygonal openings."""
import numpy as np
from scipy.spatial import Delaunay
from pathlib import Path
outer=[(-450,-330),(-435,-540),(-340,-745),(-150,-825),(150,-825),(340,-745),(435,-540),(450,-330),(390,-130),(270,-35),(115,0),(-115,0),(-270,-35),(-390,-130)]
left=[(-340,-500),(-300,-550),(-150,-535),(-62,-455),(-115,-315),(-215,-265),(-320,-315),(-360,-405)]
right=[(-x,y) for x,y in reversed(left)]
nose=[(0,-260),(-70,-95),(70,-95)]
def split(p):
 q=[]
 for a,b in zip(p,p[1:]+p[:1]):
  q.append(a);q.append(((a[0]+b[0])//2,(a[1]+b[1])//2))
 return q
outer,left,right,nose=map(split,(outer,left,right,nose))
loops=[outer,left,right,nose]
def area(p):
 return abs(sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(p,p[1:]+p[:1])))/2
def on_edge(q,a,b):
 ax,ay=a;bx,by=b;x,y=q
 return abs((x-ax)*(by-ay)-(y-ay)*(bx-ax))<1e-5 and min(ax,bx)-.001<=x<=max(ax,bx)+.001 and min(ay,by)-.001<=y<=max(ay,by)+.001
def inside(q,p,bound=True):
 x,y=q;inside=False
 for a,b in zip(p,p[1:]+p[:1]):
  if on_edge(q,a,b):return bound
  ax,ay=a;bx,by=b
  if (ay>y)!=(by>y) and x<(bx-ax)*(y-ay)/(by-ay)+ax:inside=not inside
 return inside
def valid(q):return inside(q,outer,True) and not any(inside(q,p,False) for p in loops[1:])
verts=[];indices=[]
for p in loops:
 indices.append(list(range(len(verts),len(verts)+len(p))));verts.extend(p)
for y in range(-775,-35,100):
 for x in range(-400,451,100):
  if valid((x,y)) and all((x-i)**2+(y-j)**2>35**2 for i,j in verts):verts.append((x,y))
pts=np.array(verts,dtype=float);triangles=[]
for ix in Delaunay(pts).simplices:
 a,b,c=pts[ix]
 if all(valid(q) for q in [(a+b+c)/3,(a+b)/2,(b+c)/2,(c+a)/2]):
  triangles.append(tuple(map(int,ix)))
wanted=area(outer)-sum(area(p) for p in loops[1:])
got=sum(area([verts[i] for i in t]) for t in triangles)
print('face area',wanted,got,'ratio',got/wanted,'vertices',len(verts),'triangles',len(triangles))
assert .98<=got/wanted<=1.002
with open('src/day_skull_mesh.h','w') as f:
 f.write('/* Independent constrained-like faceted front, generated from original design estimates. */\n')
 f.write('static const short skull_xy[][2]={'+','.join('{%d,%d}'%p for p in verts)+'};\n')
 f.write('static const unsigned char skull_faces[][3]={'+','.join('{%d,%d,%d}'%a for a in triangles)+'};\n')
 for name,ids in zip(('outer','left','right','nose'),indices):
  f.write('static const unsigned char skull_'+name+'[]={'+','.join(map(str,ids))+'};\n')

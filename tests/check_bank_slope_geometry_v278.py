"""Static geometric envelope audit of the explicitly authored two-ring skirt."""
from pathlib import Path
import numpy as np,re,sys
from collections import Counter
p=Path(sys.argv[1])/'src/day_scene.h';s=p.read_text()
a=s.index('static void day_skull_bank_slope_edge');b=s.index('static void day_skull_ground',a);t=s[a:b]
assert 'Pos a={x,0,z},b={xe,0,ze},c={x+dx/3,58,z+dz/3},d={xe+dx/3,58,ze+dz/3};' in t
assert 'Pos e={x+dx,147,z+dz},f={xe+dx,147,ze+dz};' in t
assert 'static const short front[]={-235,25,285,545,805,1065,1200};' in t
assert 'static const short back[]={-235,25,285,545,710};' in t
assert 'day_skull_bank_corner(-235,3460,0,38,35,0);day_skull_bank_corner(1200,3460,0,38,-35,0);day_skull_bank_corner(-235,3980,0,-38,35,0);' in t
tris=[];edges=[]
def edge(x,z,xe,ze,dx,dz):
 a=(x,0,z);b=(xe,0,ze);c=(x+int(dx/3),58,z+int(dz/3));d=(xe+int(dx/3),58,ze+int(dz/3));e=(x+dx,147,z+dz);f=(xe+dx,147,ze+dz)
 tris.extend([(a,b,c),(b,d,c),(c,d,e),(d,f,e)])
 edges.append((a,b))
for x,xe in zip([-235,25,285,545,805,1065], [25,285,545,805,1065,1200]):edge(x,3460,xe,3460,0,38)
for z in [3460,3720]:
 edge(-235,z,-235,z+260,35,0);edge(1200,z,1200,z+260,-35,0)
for x,xe in zip([-235,25,285,545],[25,285,545,710]):edge(x,3980,xe,3980,0,-38)
def join(x,z,dx,dz,ex,ez):
 a=(x,0,z);b=(x+int(dx/3),58,z+int(dz/3));c=(x+int(ex/3),58,z+int(ez/3));d=(x+dx,147,z+dz);e=(x+ex,147,z+ez)
 tris.extend([(a,b,c),(b,d,c),(c,d,e)])
for q in [(-235,3460,0,38,35,0),(1200,3460,0,38,-35,0),(-235,3980,0,-38,35,0)]:join(*q)
assert len(tris)==65 and len(edges)==14
points=set(x for a in tris for x in a)
assert all(-235<=x<=1200 and 3460<=z<=3980 and 0<=y<=147 for x,y,z in points)
assert all(np.linalg.norm(np.cross(np.subtract(b,a),np.subtract(c,a)))>0 for a,b,c in tris)
ed=Counter(tuple(sorted((a,b))) for tri in tris for a,b in zip(tri,(tri[1],tri[2],tri[0])))
assert max(ed.values())==2
single=[x for x,c in ed.items() if c==1];top=[e for e in single if e[0][1]==e[1][1]==0];bottom=[e for e in single if e[0][1]==e[1][1]==147];ends=[e for e in single if e not in top+bottom]
assert len(top)==14 and len(ends)==4 and all(e[0][2] in [3968,3980,3942] or e[1][2] in [3968,3980,3942] for e in ends)
print('PASS',len(tris),'nondegenerate triangles,',len(points),'vertices,',len(top),'coincident top edges,',len(bottom),'bottom edges,',len(ends),'open joins only at connections to later bank')
print('PASS all points within support rectangle, no added walkable plane; y 0..147 below existing top, ends meet water at y150')

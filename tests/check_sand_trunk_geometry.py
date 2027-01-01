"""Verify site/shape preservation and conservative expanded convex bases.
The PS1 render and movement share the exact same fixed-point radius formula.
The host octant formula is only a nominal check; native vertex RAM readback
provides the actual SDK fixed-point coordinates for the polygon proof.
"""
from pathlib import Path
from fractions import Fraction
import re,sys
b,c,probe=map(Path,sys.argv[1:]);s=(b/'src/sand_scene.h').read_text();t=(c/'src/sand_scene.h').read_text()
sites=[tuple(map(int,m))for m in re.findall(r'\bsand_trunk\((-?\d+),(-?\d+),(\d+),(\d+)\);',s)]
# Render order is late then early, as in baseline direct call blocks.
early=re.search(r'#define SAND_TRUNKS_EARLY\(M\) (.*)',t).group(1)
late=re.search(r'#define SAND_TRUNKS_LATE\(M\) (.*)',t).group(1)
new=[tuple(map(int,m))for m in re.findall(r'M\((-?\d+),(-?\d+),(\d+),(\d+)\)',late+';'+early)]
assert sites==new and len(sites)==12
assert 'SAND_TRUNKS_LATE(sand_trunk);' in t and 'SAND_TRUNKS_EARLY(sand_trunk);' in t
shape=list(map(int,re.search(r'short shape\[\]=\{([^}]+)\}',s).group(1).split(',')))
assert list(map(int,re.search(r'short sand_trunk_shape\[\]=\{([^}]+)\}',t).group(1).split(',')))==shape
assert 'int a=i*512,rr=SAND_TRUNK_RR(x,r,j,i);' in t
assert 'int a=i*512,rr=r+(j==0?55:j==2?-18:0)+(shape[(i+(x<0?2:0))&7]>>(j!=0));' in s
assert 'if(h!=9999&&!sand_trunk_solid(nx,nz)&&' in t
cs=[4096,2896,0,-2896,-4096,-2896,0,2896];sn=[0,2896,4096,2896,0,-2896,-4096,-2896]
records=[]
for fmt in ('exe','cue'):
 lines=[tuple(map(int,l.split()[1:]))for l in (probe/'build'/f'vertices-{fmt}'/'trace.log').read_text().splitlines()if l.startswith('SANDTRUNKVERT ')]
 assert len(lines)==96 and [(n,k)for n,k,x,z in lines]==[(n,k)for n in range(12)for k in range(8)]
 records.append(lines)
assert records[0]==records[1]
print('PASS 96 actual guest vertex coordinates: EXE and CUE identical')
for idx,(tx,tz,r,h) in enumerate(new):
 nominal=[(tx+((r+55+shape[(i+(2 if tx<0 else 0))&7])*cs[i]>>12),tz+((r+55+shape[(i+(2 if tx<0 else 0))&7])*sn[i]>>12)) for i in range(8)]
 v=[(x,z)for n,k,x,z in records[0] if n==idx]
 assert len(v)==8 and max(abs(x-a) for (x,z),(a,b) in zip(v,nominal))<=1 and max(abs(z-b)for (x,z),(a,b)in zip(v,nominal))<=1
 hp=[]
 for i,(x,z) in enumerate(v):
  nx,nz=v[(i+1)&7];ex,ez=nx-x,nz-z
  # ex*(Z-z)-ez*(X-x)>=-35*(|ex|+|ez|)
  A,B=-ez,ex;D=A*x+B*z-35*(abs(ex)+abs(ez));hp.append((A,B,D))
  assert all(A*px+B*pz>=A*x+B*z for px,pz in v),(tx,tz,i)
  # Every point of the base Minkowski-expanded by the paw square satisfies the expanded halfplane.
  assert all(A*(px+dx)+B*(pz+dz)>=D for px,pz in v for dx in (-35,35)for dz in (-35,35))
 verts=[]
 for i,(A,B,D) in enumerate(hp):
  for E,F,G in hp[i+1:]:
   den=A*F-B*E
   if den==0:continue
   x,z=Fraction(D*F-B*G,den),Fraction(A*G-D*E,den)
   if all(a*x+b*z>=d for a,b,d in hp):verts.append((x,z))
 assert len(set(verts))>=8
 assert all(abs(x-tx)<=r+110 and abs(z-tz)<=r+110 for x,z in verts),(tx,tz)
 print('PASS trunk',tx,tz,'8 convex base vertices, expanded boundary inside coarse guard')
print('PASS all 12 original trunk sites/order, shared exact shape, conservative base coverage and coarse bounds')

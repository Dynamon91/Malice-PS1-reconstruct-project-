"""Independent skull front reconstruction from supplied C696–706.
Angled broad socket openings and low triangular nasal opening. Smooth harmonic
deformation of the existing front with fixed outer envelope and same topology.
No source pixels embedded."""
from pathlib import Path
import numpy as np,re,sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
f=root/'src/day_skull_mesh.h';s=f.read_text()
p=re.search(r'(static const short skull_xy\[\]\[2\]=\{)(.*?)(\};)',s)
v=np.array([list(map(int,x)) for x in re.findall(r'\{(-?\d+),(-?\d+)\}',p.group(2))],dtype=float)
m=re.search(r'skull_faces\[\]\[3\]=\{(.*?)\};',s)
tris=np.array([list(map(int,x)) for x in re.findall(r'\{(\d+),(\d+),(\d+)\}',m.group(1))]);out=v.copy()
l=np.array([[-350,-535],[-330,-565],[-305,-576],[-235,-545],[-155,-510],[-102,-482],[-50,-455],[-78,-370],[-123,-290],[-173,-263],[-222,-241],[-280,-267],[-337,-304],[-365,-352],[-382,-412],[-375,-475]])
out[28:44]=l
for i in range(44,60):
 j=np.argmin(((v[28:44]-[-v[i,0],v[i,1]])**2).sum(axis=1));out[i]=[-l[j,0],l[j,1]]
assert len(set(tuple(x) for x in out[44:60]))==16
# Broaden the nose and lower the base towards the observed shoreline.
out[60:66]=[[0,-235],[-43,-148],[-76,-36],[0,-36],[76,-36],[43,-148]]
# Solve harmonic displacements at non-boundary interior points.
edges=[set() for _ in v]
for a,b,c in tris:
 for x,y in [(a,b),(b,c),(c,a)]:
  edges[x].add(y);edges[y].add(x)
unknown=list(range(66,len(v)));loc={x:i for i,x in enumerate(unknown)};A=np.zeros((len(unknown),len(unknown)));B=np.zeros((len(unknown),2))
for k,i in enumerate(unknown):
 for j in edges[i]:
  w=1/max(1,np.linalg.norm(v[j]-v[i]));A[k,k]+=w
  if j in loc:A[k,loc[j]]-=w
  else:B[k]+=w*(out[j]-v[j])
out[unknown]=v[unknown]+np.linalg.solve(A,B)
def area(x):
 a,b,c=x[tris].transpose(1,0,2);u=b-a;w=c-a;return u[:,0]*w[:,1]-u[:,1]*w[:,0]
base=area(v);assert np.all(base!=0)
# If needed reduce deformation to retain all winding and avoid tiny faces.
for amount in [.65,.6,.5]:
 u=np.rint(v+amount*(out-v)).astype(int);z=area(u)
 if np.all(z*base>0) and np.min(abs(z))>=100:break
else:raise ValueError('inverted face')
assert np.array_equal(u[:28],v[:28])
print('deformation',amount,'min doubled area',int(np.min(abs(z))),'changed vertices',int(np.any(u!=v,axis=1).sum()))
f.write_text(s[:p.start(2)]+','.join('{%d,%d}'%tuple(x) for x in u)+s[p.end(2):])
# Source-like blue/teal stone: bright upper brow, darker cheek, natural low
# contrast weathering with gently curved radial grooves; no baked eye holes.
f=root/'src/day_textures.h';s=f.read_text();q=re.search(r'(static const uint16_t day_skull_stone_tex_palette\[)(\d+)(\][^=]*=\{)(.*?)(\};\s*static const uint8_t day_skull_stone_tex_indices\[4096\][^=]*=\{)(.*?)(\};)',s,re.S);assert q
y,x=np.mgrid[0:64,0:64];rng=np.random.default_rng(274)
broad=7*np.sin(x*.17+y*.09)+4*np.cos(x*.29-y*.16)+3*np.sin(x*.51+y*.23)
radians=np.arctan2(y-36,x-31);rad=np.hypot(y-36,x-31);groove=3.0*np.sin(radians*19+rad*.18)+2.0*np.sin(rad*.44+radians*11)
mottle=2.2*np.sin(x*.71+y*.51)+rng.normal(0,1.3,(64,64))
# Soft lower fall-off and upper brow light.
light=30-50*(y/63)**1.5 + broad+groove+mottle
red=38+light*.46;green=100+light*.90;blue=113+light
a=np.stack((red,green,blue),-1);a=np.clip(np.round(a/8),0,31).astype(np.uint16)
words=(a[:,:,0]|a[:,:,1]<<5|a[:,:,2]<<10).ravel();pal,i=np.unique(words,return_inverse=True)
assert len(pal)<=256 and np.all(pal)
fmt=lambda a,k: ',\n'.join(','.join(f'0x{x:0{k}x}' for x in a[i:i+16]) for i in range(0,len(a),16))
f.write_text(s[:q.start(2)]+str(len(pal))+q.group(3)+'\n'+fmt(pal,4)+'\n'+q.group(5)+'\n'+fmt(i,2)+'\n'+s[q.end(6):])
print('palette',len(pal))

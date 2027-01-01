"""Independent 64x64 translucent PS1 smoke/cloud tile. No source frames."""
from pathlib import Path
import math,random
N=64; rng=random.Random(179)
grid=[[rng.random() for x in range(9)] for y in range(9)]
fine=[[rng.random() for x in range(17)] for y in range(17)]
def noise(a,x,y):
 n=len(a)-1;u=x*n/63;v=y*n/63;i=min(n-1,int(u));j=min(n-1,int(v))
 u=u-i;v=v-j;u=u*u*(3-2*u);v=v*v*(3-2*v)
 return ((1-u)*a[j][i]+u*a[j][i+1])*(1-v)+((1-u)*a[j+1][i]+u*a[j+1][i+1])*v
def value(x,y):
 u=(x-31.5)/31.5;v=(y-31.5)/31.5
 # Overlapping billowing lobes, tapered edges and correlated mottling.
 shape=0
 for a,b,rx,ry,w in [(-.30,-.20,.7,.59,.79),(.28,.11,.67,.67,.83),(-.19,.40,.65,.52,.71),(.19,-.38,.54,.52,.68),(.03,.02,.78,.79,.64)]:
  q=((u-a)/rx)**2+((v-b)/ry)**2
  shape=max(shape,w*math.exp(-2.2*q))
 n=noise(grid,x,y);m=noise(fine,x,y)
 edge=max(0,1-(u*u+v*v)*(.74+.26*n))
 edge=edge*edge*(3-2*edge)
 # Sparse irregular low-density gaps and mottled billows rather than
 # identical circular blobs. Both noise fields are spatially coherent.
 density=shape*edge*(.27+.92*n+.55*m)
 if n<.22 and m<.34:density*=.62
 k=round(31*density)
 if k<=2:return 0
 k=min(31,k)
 return 0x8000|(k|(k<<5)|(k<<10))
values=[value(x,y) for y in range(N) for x in range(N)]
assert any(v==0 for v in values) and all(v==0 or v&0x8000 for v in values)
p=sorted(set(values));i=[p.index(x) for x in values]
def emit(name,typ,a,fmt,n):return f"static const {typ} {name}[{len(a)}] __attribute__((aligned(4)))={{\n"+''.join(','.join(fmt(x) for x in a[i:i+n])+',\n' for i in range(0,len(a),n))+'};\n'
root=Path(__file__).resolve().parents[1]
(root/'src/wing_smoke_texture.h').write_text('/* Original soft cloud; all nonzero RGB555 words carry STP. */\n'+emit('wing_smoke_palette','uint16_t',p,lambda x:f'0x{x:04x}',16)+emit('wing_smoke_indices','uint8_t',i,lambda x:f'0x{x:02x}',24))
print(len(p),'palette colours,',sum(x!=0 for x in values),'semitransparent pixels')

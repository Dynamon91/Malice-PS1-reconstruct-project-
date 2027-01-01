from pathlib import Path
import math,re,random,sys
import numpy as np
p=Path(sys.argv[2] if len(sys.argv)>2 else 'malice-ps1-v201-ruin-moss-organic/src/moon_platform_textures.h')
s=Path(sys.argv[1]).read_text() if len(sys.argv)>1 else p.read_text();m=re.search(r'(static const uint16_t moon_platform_tex\[8192\][^{]*\{)(.*?)(\};)',s,re.S);u=[int(x,16)for x in re.findall(r'0x[0-9a-fA-F]+',m.group(2))];a=np.array(u).reshape(64,128);v=a.copy()
def pack(c):
 r,g,b=[max(0,min(31,round(z*31/255)))for z in c];return max(1,r|g<<5|b<<10)
rng=random.Random(286)
# Uneven short clusters, not parallel repeating stripes. Tile-space toroidal
# distances keep the authored 64x64 ground material seamless.
leaves=[]
for _ in range(18):
 cx,cy=rng.uniform(0,64),rng.uniform(0,64);ang=rng.uniform(0,math.tau)
 for k in range(5):
  x=(cx+rng.uniform(-6,6))%64;y=(cy+rng.uniform(-6,6))%64
  theta=ang+rng.uniform(-.75,.75);leaves.append((x,y,math.cos(theta),math.sin(theta),rng.uniform(3.2,7.5),rng.uniform(1.3,3.0),rng.uniform(8,19)))
for y in range(64):
 for x in range(64):
  q=x*math.tau/64;w=y*math.tau/64
  field=math.sin(2*q+w+0.4*math.sin(2*w))+math.cos(q-3*w)+.5*math.sin(4*q-2*w)
  g0=(int(a[y,x])>>5)&31
  green=18+5*field+0.8*(g0-10)
  add=0;shadow=0
  for cx,cy,cs,sn,l,width,amp in leaves:
   dx=(x-cx+32)%64-32;dy=(y-cy+32)%64-32
   along=(dx*cs+dy*sn)/l;across=(-dx*sn+dy*cs)/width
   if abs(along)>1:continue
   taper=(1-along*along)**.6
   if abs(across)<taper:
    val=amp*(1-abs(across)/max(taper,.1))*(.5+.5*taper)
    add=max(add,val*(1.0 if across>=-.2 else .65))
   if taper<=across<taper+.6:shadow=max(shadow,4*(1-(across-taper)/.6))
  green=max(4,min(49,green+add-shadow));red=max(1,green*.17+1.5*math.sin(2*q+w));blue=max(1,green*.17+2*math.cos(3*q-w))
  v[y,x]=pack((red,green,blue))
w=v.reshape(-1).tolist();body='\n'+''.join(' '+','.join(f'0x{x:04x}'for x in w[i:i+16])+',\n'for i in range(0,len(w),16))
p.write_text(s[:m.start()]+m.group(1)+body+m.group(3)+s[m.end():])
print('changed ground words',sum(x!=y for x,y in zip(u,w)))

"""Conservative walkable low stone support: actual top triangulation and
native body envelope per 10-unit vertical band. Independently estimated."""
from pathlib import Path
import numpy as np,math
from scipy.ndimage import minimum_filter1d,minimum_filter
VX=[-350,-275,-222,-235,-285,-350,-387,-392]
VZ=[-154,-118,-8,152,282,260,131,-22]
TX=[-332,-284,-263,-271,-299,-344,-359,-361]
TZ=[-92,-67,10,140,214,191,109,-10]
TY=[-31,-44,-51,-48,-32,-30,-41,-36]
C=(-314,-53,51)
HULL=[10874,10874,10413,9962,6409,5450]
rim=list(zip(VX,[0]*8,VZ));top=list(zip(TX,TY,TZ))
# 5-unit dense raster, conservative dilation for sampled body envelope.
x0,z0=-570,-330
xs=np.arange(x0,-39,5);zs=np.arange(z0,461,5);xx,zz=np.meshgrid(xs,zs)
floor=np.zeros(xx.shape)
for i in range(8):
 j=(i+1)%8
 for a,b,c in [(top[i],top[j],C),(rim[i],rim[j],top[i]),(rim[j],top[j],top[i])]:
  den=(b[2]-c[2])*(a[0]-c[0])+(c[0]-b[0])*(a[2]-c[2]);assert den
  u=((b[2]-c[2])*(xx-c[0])+(c[0]-b[0])*(zz-c[2]))/den
  v=((c[2]-a[2])*(xx-c[0])+(a[0]-c[0])*(zz-c[2]))/den
  w=1-u-v;m=(u>=-1e-8)&(v>=-1e-8)&(w>=-1e-8)
  floor=np.minimum(floor,np.where(m,u*a[1]+v*b[1]+w*c[1],0))
# 2.5-unit raster rounding and one grid cell are safety margins.
floor=minimum_filter(floor,size=3,mode='constant',cval=0)
surface=np.zeros(floor.shape)
for band,r2 in enumerate(HULL):
 radius=math.ceil(math.sqrt(r2))+4;n=math.ceil(radius/5)
 expanded=np.zeros_like(floor)
 for dz in range(-n,n+1):
  half=int(math.sqrt(max(0,radius*radius-(dz*5)**2))//5)
  row=minimum_filter1d(floor,2*half+1,axis=1,mode='constant',cval=0)
  if dz>0:row=np.pad(row,((dz,0),(0,0)),constant_values=0)[:-dz]
  elif dz<0:row=np.pad(row,((0,-dz),(0,0)),constant_values=0)[-dz:]
  expanded=np.minimum(expanded,row)
 surface=np.minimum(surface,expanded+band*10)
surface=minimum_filter(surface,size=3,mode='constant',cval=0)
# Encode sample values and take min of the four adjacent cells at runtime.
gx=np.arange(-550,-59,10);gz=np.arange(-300,441,10)
table=np.clip(-np.floor(surface[(gz-z0)//5][:,(gx-x0)//5]),0,60).astype(int)
starts=[0];runs=[]
for row in table:
 start=0
 for i in range(1,len(row)+1):
  if i==len(row) or row[i]!=row[start]:
   runs.extend((i-1,int(row[start])));start=i
 starts.append(len(runs)//2)
with Path('src/escort_left_stone_clearance.h').open('w')as f:
 f.write('/* Independent support map, generated from actual stone triangles. */\n')
 f.write(f'#define STONE_X0 ({gx[0]})\n#define STONE_Z0 ({gz[0]})\n#define STONE_NX {len(gx)}\n#define STONE_NZ {len(gz)}\n')
 f.write('static const unsigned short stone_rows[STONE_NZ+1]={'+','.join(map(str,starts))+'};\nstatic const unsigned char stone_runs[]={\n')
 for i in range(0,len(runs),32):f.write(','.join(map(str,runs[i:i+32]))+',\n')
 f.write('};\n')
print('support range',table.max(),'cells',table.size,'runs',len(runs)//2)

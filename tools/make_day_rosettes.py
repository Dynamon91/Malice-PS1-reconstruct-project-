"""Generate independent broad-leaf shape from estimated existing anchors.
All vertices use the same integer root surface as the visual reconstruction."""
from pathlib import Path
import math,re
p=Path('src/day_scene.h');s=p.read_text()
v=[tuple(map(int,m))for m in re.findall(r'\{(-?\d+),(-?\d+)\}',s.split('day_root_xz[4][12][2]={')[1].split('};')[0])]
mesh=[v[i:i+12]for i in range(0,len(v),12)]
ys=[0,-10,-86,-235]
def tri(x,z,a,b,c,y1,y2,y3):
 det=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
 if not det:return 0
 wb=(x-a[0])*(c[1]-a[1])-(z-a[1])*(c[0]-a[0]);wc=(b[0]-a[0])*(z-a[1])-(b[1]-a[1])*(x-a[0]);wa=det-wb-wc
 if det<0:det=-det;wa=-wa;wb=-wb;wc=-wc
 if min(wa,wb,wc)<0:return 0
 return int((wa*y1+wb*y2+wc*y3)/det)
def ground(x,z):
 x+=490;z-=570;h=0
 if x*x+z*z>=570*570:return 0
 for i in range(12):
  k=(i+1)%12
  for j in range(3):
   a,b=mesh[j][i],mesh[j][k];c,d=mesh[j+1][i],mesh[j+1][k]
   h=min(h,tri(x,z,c,d,a,ys[j+1],ys[j+1],ys[j]),tri(x,z,d,b,a,ys[j+1],ys[j],ys[j]))
 return h
def trig(a,cos=True):
 w=((a-(0 if cos else 1024)+1024)&2047)-1024;v=w*w>>6;q=((19900-((879*v)>>12))*v)>>16
 return q-4096 if ((a+(1024 if cos else 0))&2048) else 4096-q
anchors=[(-160,330,56,17),(-70,476,49,19)]
fronds=[]
for x,z,scale,seed in anchors:
 leaves=[]
 for j in range(6):
  ang=(seed*173+j*4096//6+(j%3)*87)&4095;cs,sn=trig(ang),trig(ang,False)
  length=scale*(89+((seed*19+j*31)%23))//100;width=scale*(28+(j%3)*3)//100
  rows=[(4,0,4),(length*56//100,width,5),(length*89//100,width//2,5),(length,0,5),(length*89//100,-width//2,5),(length*56//100,-width,5),(length*53//100,0,13+(j%3)*2)]
  verts=[]
  for dist,side,raiseby in rows:
   xx=x+((dist*cs)>>12)-((side*sn)>>12);zz=z+((dist*sn)>>12)+((side*cs)>>12);yy=ground(xx,zz)-raiseby
   assert (xx+490)**2+(zz-570)**2>308**2
   verts.append(f'{{{xx},{yy},{zz}}}')
  leaves.append('  {'+','.join(verts)+'}')
 fronds.append(' {\n'+',\n'.join(leaves)+'\n }')
h='/* Independent broad green rosettes at the existing two local anchors. */\nstatic const Pos day_rosette_leaves[2][6][7]={\n'+',\n'.join(fronds)+'\n};\n'
Path('src/day_rosette_mesh.h').write_text(h)

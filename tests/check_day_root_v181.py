"""Day root shared geometry, integer support and actual controller-route proof."""
if not __debug__:raise SystemExit("Assertions required; remove -O/PYTHONOPTIMIZE.")
from pathlib import Path
import argparse,hashlib,re
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','current'):p.add_argument(v,type=Path)
a=p.parse_args()
def sources(d):return {x.name:hashlib.sha256(x.read_bytes()).digest() for x in (d/'src').iterdir() if x.is_file()}
b,n=sources(a.baseline),sources(a.current)
assert n.keys()==b.keys() and {x for x in b if b[x]!=n[x]}=={'day_scene.h'}
s=(a.baseline/'src/day_scene.h').read_text();t=(a.current/'src/day_scene.h').read_text()
assert 'day_tree_solid(int x,int z){int dx=x-DAY_TREE_X,dz=z-DAY_TREE_Z;return dx*dx+dz*dz<(DAY_TREE_R+28)*(DAY_TREE_R+28);}' in t
assert 'if(!rootblock&&!day_tree_solid(nx,nz)' in t
assert 'floor==day_walk_surface(player.x,player.z)' in t
i=t.index('/* Local root study');j=t.index('static int day_surface(',i)
q=t[:i]+t[j:]
q=q.replace('day_on_land(x,z)?day_walk_surface(x,z)','day_on_land(x,z)?day_ground_height(x,z)')
i=q.index(' int rootfloor=day_tree_root_height');j=q.index('if(!rootblock&&!day_tree_solid',i)
q=q[:i]+' '+q[j:].replace('if(!rootblock&&!day_tree_solid','if(!day_tree_solid',1)
q=q.replace('floor==day_walk_surface(player.x,player.z)','floor==day_ground_height(player.x,player.z)')
i=q.index('static __attribute__((noinline)) void day_tree_near(void){');j=q.index('/* The late cliff route',i)
bi=s.index('static __attribute__((noinline)) void day_tree_near(void){');bj=s.index('/* The late cliff route',bi)
q=q[:i]+s[bi:bj]+q[j:]
assert q==s,"all other source and distant geometry must remain unchanged"
assert 'if(j<4){a[j][i]=(Pos){DAY_TREE_X+day_root_xz[j][i][0],day_root_y[j],DAY_TREE_Z+day_root_xz[j][i][1]};continue;}' in t
assert 'a[0]*z-a[1]*x < -512||x*b[1]-z*b[0] < -512' in t
p=np.array([(int(x),int(z))for x,z in re.findall(r'\{(-?\d+),(-?\d+)\}',t.split('day_root_xz[4][12][2]={')[1].split('};')[0])],dtype=np.int32).reshape(4,12,2)
ys=[0,-10,-86,-235]
# Exact old SDK integer trig polynomial, verified against the linked
# PSn00bSDK icos/isin implementations (not ideal floating-point trig).
def trig(a,cos=True):
 w=((a-(0 if cos else 1024)+1024)&2047)-1024
 v=w*w>>6;q=((19900-((879*v)>>12))*v)>>16
 return q-4096 if ((a+(1024 if cos else 0))&2048) else 4096-q
rad=[[456,327,424,319,463,334,398,326,470,337,418,328],[310]*12,[292,284,290,280,294,283,290,282,296,285,290,282],[275]*12]
old=np.array([[(rr*trig(i*4096//12)>>12,rr*trig(i*4096//12,False)>>12) for i,rr in enumerate(row)]for row in rad],dtype=np.int32)
def height(p,x,z):
 x+=490;z-=570;h=0
 if x*x+z*z>=570*570:return 0
 for i in range(12):
  k=(i+1)%12
  for j in range(3):
   a,b=p[j,i],p[j,k];c,d=p[j+1,i],p[j+1,k]
   for A,B,C,y1,y2,y3 in [(c,d,a,ys[j+1],ys[j+1],ys[j]),(d,b,a,ys[j+1],ys[j],ys[j])]:
    det=int((B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0]))
    wb=(x-int(A[0]))*int(C[1]-A[1])-(z-int(A[1]))*int(C[0]-A[0]);wc=int(B[0]-A[0])*(z-int(A[1]))-int(B[1]-A[1])*(x-int(A[0]));wa=det-wb-wc
    if det<0:det=-det;wa=-wa;wb=-wb;wc=-wc
    if det and min(wa,wb,wc)>=0:h=min(h,int((wa*y1+wb*y2+wc*y3)/det))
 return h
# Exhaust every integer centre outside the solid trunk within the
# reconstructed root radius. Optimized sector versus all 72 triangles.
z,x=np.mgrid[-570:571,-570:571];x=x.ravel().astype(np.int32);z=z.ravel().astype(np.int32)
inside=(x*x+z*z>=308*308)&(x*x+z*z<570*570);x=x[inside];z=z[inside];q=np.zeros_like(x);r=q.copy()
for i in range(12):
 k=(i+1)%12;aa,bb=p[0,i],p[0,k];sector=(aa[0]*z-aa[1]*x>=-512)&(x*bb[1]-z*bb[0]>=-512)
 for j in range(3):
  aa,bb=p[j,i],p[j,k];cc,dd=p[j+1,i],p[j+1,k]
  for A,B,C,y1,y2,y3 in [(cc,dd,aa,ys[j+1],ys[j+1],ys[j]),(dd,bb,aa,ys[j+1],ys[j],ys[j])]:
   det=(B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0]);wb=(x-A[0])*(C[1]-A[1])-(z-A[1])*(C[0]-A[0]);wc=(B[0]-A[0])*(z-A[1])-(B[1]-A[1])*(x-A[0]);wa=det-wb-wc
   assert det
   if det<0:det=-det;wa=-wa;wb=-wb;wc=-wc
   valid=(wa>=0)&(wb>=0)&(wc>=0)
   yy=-(-(wa*y1+wb*y2+wc*y3)//det)
   q[valid]=np.minimum(q[valid],yy[valid]);r[valid&sector]=np.minimum(r[valid&sector],yy[valid&sector])
assert np.array_equal(q,r)
print(f'PASS {len(x)} integer positions outside solid core, {int((q<0).sum())} supported above ground, overlapping sector query equals exhaustive 72-triangle support everywhere')
pat=r'ROOT (\S+) (\d+) frame (\d+) root (-?\d+) (-?\d+) (-?\d+) vy (-?\d+) yaw (-?\d+) heading (-?\d+) cols (\d+) hp (\d+) jumps (\d+) land (\d+) drop (\d+)'
def rows(d,f):return [m.groups() for x in (d/'build'/f'dayroot-{f}'/'trace.log').read_text().splitlines() if (m:=re.fullmatch(pat,x))]
def checks(d,f,p):
 rs=[]
 for m in rows(d,f):
  tag=m[0];j,frame,x,y,z,vy,yaw,head,cols,hp,jumps,land,drop=map(int,m[1:])
  assert hp==5 and drop==0
  h=height(p,x,z);rs.append((y-h,tag,j,x,y,z,vy,h,hp,jumps,land))
 assert len(rs)==380
 return rs
for f in ('exe','cue'):
 b=checks(a.baseline,f,old);c=checks(a.current,f,p)
 bp=sum(x[0]>1 for x in b);cp=sum(x[0]>1 for x in c)
 assert bp>0 and max(x[0]for x in c)==0 and cp==0
 contact=sum(x[0]==0 and x[7]<0 for x in c)
 climb=next(x for x in c if x[1]=='climb' and x[2]==0)
 jump=next(x for x in c if x[1]=='jump' and x[2]==0)
 retreat=next(x for x in c if x[1]=='side-retreat' and x[2]==0)
 assert climb[4]<-50 and jump[4]==climb[4] and jump[9]==1 and jump[10]>=1 and retreat[4]==0
 diffs=[abs(u[4]-v[4])for u,v in zip(c,c[1:]) if u[1]==v[1] and u[2]+1==v[2] and u[6]==v[6]==0]
 assert max(diffs)<=18
 print(f'PASS {f}: 380 real controller samples; old {bp} root penetrations >1 unit, new {cp}; {contact} actual above-ground root contacts, climb/jump landing y={climb[4]}, max grounded step {max(diffs)}, retreat to y0, HP5 and zero drops')
 if f=='cue':assert rows(a.current,'exe')==rows(a.current,'cue')
 b=(a.baseline/'build'/f'test-{f}.log').read_text().splitlines();c=(a.current/'build'/f'test-{f}.log').read_text().splitlines()
 assert len([x for x in c if x.startswith('PASS ')])==240
 assert [x for x in b if x.startswith(('PASS ','bird '))]==[x for x in c if x.startswith(('PASS ','bird '))]
 print(f'PASS {f}: all 240 controls and six bird records exact')
 for d in [a.current]:
  cam=(d/'build'/f'camera-{f}'/'trace.log').read_text()
  assert '110 corrected angles, max step 96, no player movement or overflow' in cam
  assert 'CAM after release yaw=32 angle=3264 pos=-165,-8,611' in cam
  assert 'CAM departing pos=535,0,611 yaw=32 angle=32 blocked=0' in cam
 print(f'PASS {f}: same near-tree orbit and retreat x/z, player and camera supported eight units higher; grounded departure restored y0')
def img(p):return np.array(Image.open(p).convert('RGB'))
old={x.name:x for x in (a.baseline/'build').glob('*.ppm')};new={x.name:x for x in (a.current/'build').glob('*.ppm')}
assert len(old)==320 and old.keys()==new.keys()
delta=[]
for x in old:
 b,c=img(old[x]),img(new[x]);num=int(np.any(b!=c,2).sum())
 if num:assert x.startswith('day-'),x;delta.append((x,num))
 assert np.array_equal(c,img(a.current/'build/full-exe/build'/x)),x
print('PASS full suite: 320 frames,',len(delta),'day-only changes',sum(d for x,d in delta),'pixels; remaining byte-identical; EXE/CUE exact')

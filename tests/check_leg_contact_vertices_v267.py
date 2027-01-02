"""Offline rational frustum tests with native actor vertices from diagnostic RAM.
Baseline has known phases only (uncollected standing or fully lowered).
Candidate contains native lower phase for all birds. ±1 bend rounding tolerance.
Repeated triangle submissions are not individual collisions.
"""
from pathlib import Path
import numpy as np,struct,math,sys
def audit(p,extended):
 d=p.read_bytes();pos=0;rows=[];hits=[];verts=0;count=16 if extended else 13
 while pos<len(d):
  values=struct.unpack_from('<'+'i'*count,d,pos);pos+=4*count
  frame,pose,x,y,z,heading,keys,land,low,n,hp,yaw,drop=values[:13]
  assert n<=4096 and n>0 and drop==0 and frame==pose+1
  v=np.frombuffer(d,dtype='<i2',count=n*3,offset=pos).reshape(-1,3).astype(np.int32);pos+=n*6
  verts+=n;rows.append((frame,pose,x,y,z,keys,n))
  hit=np.zeros(n,dtype=bool);maybe=np.zeros(n,dtype=bool)
  for i,cx in enumerate((1630,1940,2250)):
   if extended:phase=values[13+i];assert 0<=phase<=60
   elif low&(1<<i):phase=60
   elif not keys&(16<<i):phase=0
   else:continue
   top=-1050+(-310-(90+(2-i)*64)+1050)*phase//60
   scale=min(4096,max(1100,(-310-top)*4096//300))
   base=top+((235+119*(60-phase)//60)*scale>>12);foot=-324;knee=base+int((foot-base)/2)
   bend=(8*round(4096*math.sin(((pose*90+i*950)%4096)*2*math.pi/4096)))>>12
   for sign in (-1,1):
    for adjustment in (-1,0,1):
     a=(cx+sign*59,base,5580);m=(cx+sign*(125+phase*35//60),knee,5553+bend+adjustment);b=(cx+sign*107,foot,5613)
     hh=np.zeros(n,dtype=bool)
     for u,w,ru,rw in ((a,m,15+3*(60-phase)//60,8),(m,b,8,4)):
      if w[1]<u[1]:u,w,ru,rw=w,u,rw,ru
      h=w[1]-u[1]
      if h<=0:continue
      t=v[:,1]-u[1];yy=(t>0)&(t<h)
      xc=(v[:,0]-u[0])*h-(w[0]-u[0])*t;zc=(v[:,2]-u[2])*h-(w[2]-u[2])*t;r=ru*h+(rw-ru)*t
      hh|=yy&(np.abs(xc)<r)&(np.abs(zc)<r)
     if adjustment==-1:robust=hh.copy()
     else:robust&=hh
     maybe|=hh
    hit|=robust
  if maybe.any():hits.append((frame,pose,x,y,z,keys,int(hit.sum()),int(maybe.sum()),len(np.unique(v[hit],axis=0))))
 assert pos==len(d)
 print(p,len(rows),'poses',verts,'submitted vertices',sum(x[6]>0 for x in hits),'robust intersection poses',len(hits),'possible intersection poses',sum(x[6] for x in hits),'robust submitted vertex calls',sum(x[8] for x in hits),'unique points summed per pose')
 print('first possible intersections',hits[:5])
 return len(rows),verts,sum(x[6]>0 for x in hits),len(hits),sum(x[6] for x in hits),sum(x[8] for x in hits)
base,cand=map(Path,sys.argv[1:])
assert audit(base,False)==(692,2358336,33,33,2408,442)
r=audit(cand,True);assert r[2:]==(0,0,0,0)
print('PASS native actor samples; baseline standing/known-folded phases and candidate all phases')

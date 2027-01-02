#!/usr/bin/env python3
"""Compare actual PSX orbit traces to the reconstructed skull mesh.
Only existing geometry; no assertion about an unrecovered camera script.
"""
from pathlib import Path
import re,sys
import numpy as np
from collections import Counter

def mesh(header):
    s=Path(header).read_text()
    def nums(name):
        return list(map(int,re.findall(r'-?\d+',re.search(r'\b'+name+r'\[.*?\]\s*=\s*\{(.*?)\};',s).group(1))))
    xy=np.array(nums('skull_xy')).reshape(-1,2)
    points=np.array([(350+x,y,3660+x*x*65//(450*450)+(y+400)**2*48//(425*425)) for x,y in xy],dtype=float)
    tris=[points[list(a)] for a in np.array(nums('skull_faces')).reshape(-1,3)]
    def add(a,b,c):tris.append(np.array([a,b,c]))
    loop=nums('skull_outer')
    def rear(a):return np.array([350+int((a[0]-350)*3/4),a[1]+20,4055])
    for i,idx in enumerate(loop):
        a,b=points[idx],points[loop[(i+1)%len(loop)]]
        aa,bb=rear(a),rear(b)
        add(a,b,aa);add(b,bb,aa);add([350,-390,4090],aa,bb)
    for name,cx,cy in [('skull_left',-210,-400),('skull_right',210,-400),('skull_nose',0,-155)]:
        loop=nums(name)
        for i,idx in enumerate(loop):
            a,b=points[idx],points[loop[(i+1)%len(loop)]]
            aa,bb=a+[0,0,92],b+[0,0,92]
            add(a,b,aa);add(b,bb,aa);add([350+cx,cy,3775],aa,bb)
    return np.array(tris)

def intersects(o,end,tris):
    # Double-sided Moller–Trumbore for the actual finite sight segment.
    d=end-o; e1=tris[:,1]-tris[:,0];e2=tris[:,2]-tris[:,0]
    p=np.cross(d,e2);det=np.einsum('ij,ij->i',e1,p); valid=np.abs(det)>1e-8
    inv=np.zeros_like(det);inv[valid]=1/det[valid]
    t=o-tris[:,0];u=np.einsum('ij,ij->i',t,p)*inv
    q=np.cross(t,e1);v=q@d*inv;f=np.einsum('ij,ij->i',e2,q)*inv
    return bool(np.any(valid&(u>=-1e-8)&(v>=-1e-8)&(u+v<=1+1e-8)&(f>1e-5)&(f<1-1e-5)))
def read(p):
    rows={}
    for l in Path(p).read_text().splitlines():
        if not l.startswith('SKULLSTATE '):continue
        a=l.split();key=(a[1],int(a[2]),int(a[3]))
        rows[key]=(tuple(map(int,a[7:10])),int(a[11]),int(a[13]),int(a[15]),tuple(map(int,a[17:20])),int(a[21]),int(a[23]),int(a[25]))
    return rows
if __name__=='__main__':
    old,new=map(read,sys.argv[1:3]);tris=mesh(sys.argv[3])
    assert len(old)==len(new) and len(old) in (768,512) and old.keys()==new.keys()
    print('Actual reconstructed mesh triangles',len(tris))
    for label,rows in [('base',old),('candidate',new)]:
        hit=Counter();eyes=Counter();steps=Counter();big=Counter();blocked=Counter();prev={}
        for k,r in rows.items():
            root,yaw,hp,keys,eye,block,pack,drop=r
            assert not drop
            o=np.array(root)+[0,-120,0];e=np.array(eye)
            if intersects(o,e,tris):hit[k[:2]]+=1
            if -100<e[0]<800 and -825<e[1]<0 and 3660<e[2]<4090:eyes[k[:2]]+=1
            if k[:2] in prev:
                dist=round(np.linalg.norm(e-prev[k[:2]]))
                steps[k[:2]]=max(steps[k[:2]],dist)
                if dist>150:big[k[:2]]+=1
            prev[k[:2]]=e;blocked[k[:2]]+=block
        print(label,'mesh segment hits',sum(hit.values()),dict(hit),'eye broad',sum(eyes.values()),dict(eyes),'max step',dict(steps),'steps >150',dict(big),'blocked',dict(blocked))
        if label=='candidate':assert sum(hit.values())==0 and sum(eyes.values())==0 and max(steps.values())<=45
    assert all(old[k][:4]==new[k][:4] for k in old)
    print(f'PASS {len(old)} exact player positions/yaw/health/keys; all mesh sight line crossings eliminated; max eye step <=45.')

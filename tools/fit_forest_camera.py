"""One calibrated ground plane with estimated lens/height; fit relative camera.
Coordinates are arbitrary scale. Do not recover objects' depth with floor H.
"""
import numpy as np,csv,json
from scipy.optimize import least_squares
f=210.;cx=160.;cy=120.;pitch=np.deg2rad(32);height=570.;radius=620.
def unproject(p):
 p=np.array(p,float);u=(p[:,0]-cx)/f;v=(p[:,1]-cy)/f
 z=height/(np.sin(pitch)+v*np.cos(pitch))
 return np.c_[u*z,np.zeros(len(v)),z*(np.cos(pitch)-v*np.sin(pitch))-radius]
def project(p,params):
 x,h,z,yaw,pitch=params
 xx=p[:,0]-x;yy=p[:,1]+h;zz=p[:,2]-z
 sn=np.sin(yaw);cs=np.cos(yaw);sp=np.sin(pitch);cp=np.cos(pitch)
 vx=cs*xx-sn*zz;vy=cp*yy-sp*(sn*xx+cs*zz);vz=sp*yy+cp*(sn*xx+cs*zz)
 return np.c_[cx+f*vx/vz,cy+f*vy/vz]
rows=list(csv.DictReader(open('docs/forest-floor-track.csv')))
P=unproject([(float(r['x108_75']),float(r['y108_75'])) for r in rows])
Q=np.array([(float(r['x110_15']),float(r['y110_15'])) for r in rows])
train=np.array([r['fit_group']=='train' for r in rows])
r=least_squares(lambda p:(project(P[train],p)-Q[train]).ravel(),[150,570,-450,.2,pitch],bounds=([-1800,300,-1800,-1.5,.1],[1800,1000,1200,1.5,1.2]))
err=np.linalg.norm(project(P,r.x)-Q,axis=1)
print(r.x,err.round(2),'heldout RMS',np.sqrt(np.mean(err[~train]**2)))
poly=[[97,86],[122,75],[157,73],[200,70],[239,63],[272,64],[273,78],[255,95],[232,106],[199,118],[164,121],[132,117],[107,107],[97,99]]
W=unproject(poly)
print('path:',W.round().astype(int).tolist())
# ground landmarks ONLY; pod location separately estimated from assumed shadow/base.
for name,p in [('initial foot',(158,182)),('pod approximate floor',(164,79)),('barrier approximate legs',(270,54)),('left trunk base',(42,76)),('right trunk base',(268,114)),('heldout foot',(166,149))]:
 print(name,unproject([p]).round().astype(int).tolist())
data={'focal_assumed':f,'initial_camera':[0,height,-radius,0,pitch],'fit_camera':r.x.tolist(),'train_count':int(train.sum()),'holdout_count':int((~train).sum()),'train_rmse':float(np.sqrt(np.mean(err[train]**2))),'holdout_rmse':float(np.sqrt(np.mean(err[~train]**2))),'path_pixels':poly,'path_world':W.tolist(),'ground_anchor_world':P.tolist(),'heldout_pixel_errors':err[~train].tolist()}
open('docs/forest-camera-fit.json','w').write(json.dumps(data,indent=2)+'\n')

"""Planar tracking only; no elevated objects included in point selection.
Source samples are 320x240, 10 sample windows/s from 292.60 s.
Numeric fit is relative 2D floor mapping, not absolute PS1 camera recovery.
"""
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter,maximum_filter,sobel
from pathlib import Path
import csv
root=Path('reference/video03/cat-track')
imgs=[np.asarray(Image.open(p).convert('L'),dtype=float) for p in sorted(root.glob('*.png'))]
i0=6;i1=8
im=imgs[i0]
mask=Image.new('1',(320,240));d=ImageDraw.Draw(mask)
# Inside cobbles; exclude grass, Alice, pod, trees, bats, shadow.
poly=[(101,59),(128,59),(141,69),(163,64),(188,68),(213,65),(228,74),(222,83),(198,90),(167,90),(135,85),(112,76)]
d.polygon(poly,fill=1)
gx=sobel(im,axis=1);gy=sobel(im,axis=0)
a=gaussian_filter(gx*gx,1.3);b=gaussian_filter(gy*gy,1.3);c=gaussian_filter(gx*gy,1.3)
score=(a*b-c*c)-.05*(a+b)**2
spots=np.argwhere((score==maximum_filter(score,size=5)) & np.array(mask)&(score>0))
spots=[p for p in spots if all((p[1]-x)**2+(p[0]-y)**2>110 for x,y in [(88,69),(148,60),(163,48),(203,62),(271,68)])]
spots=sorted(spots,key=lambda p:score[tuple(p)],reverse=True)[:55]
def match(a,b,p,rad=24,h=4):
 x,y=map(int,p);patch=a[y-h:y+h+1,x-h:x+h+1]
 if patch.shape!=(2*h+1,2*h+1):return None
 p0=patch-patch.mean();pn=np.sqrt((p0*p0).sum())
 if pn<1:return None
 x0=max(h,x-rad);x1=min(b.shape[1]-h-1,x+rad);y0=max(h,y-rad);y1=min(b.shape[0]-h-1,y+rad)
 w=np.lib.stride_tricks.sliding_window_view(b[y0-h:y1+h+1,x0-h:x1+h+1],patch.shape)
 ww=w-w.mean(axis=(-1,-2),keepdims=True)
 s=np.einsum('ijkl,kl->ij',ww,p0)/np.maximum(1e-6,np.sqrt((ww*ww).sum(axis=(-1,-2)))*pn)
 iy,ix=np.unravel_index(s.argmax(),s.shape)
 return (x0+ix,y0+iy,float(s[iy,ix]))
tracks=[]
for idx,(y,x) in enumerate(spots):
 p=(int(x),int(y));track=[p];qs=[]
 for i in range(i0,i1):
  q=match(imgs[i],imgs[i+1],p)
  if q is None or q[2]<.60:break
  b=match(imgs[i+1],imgs[i],q[:2],rad=24)
  if b is None or np.linalg.norm(np.array(b[:2])-p)>2.8:break
  p=q[:2];track.append(p);qs.append(q[2])
 if len(track)==i1-i0+1: tracks.append((idx,np.array(track),min(qs)))
def Hfit(a,b):
 A=[]
 for (x,y),(u,v) in zip(a,b):
  A.extend([[x,y,1,0,0,0,-u*x,-u*y,-u],[0,0,0,x,y,1,-v*x,-v*y,-v]])
 _,_,s=np.linalg.svd(A);return s[-1].reshape(3,3)/s[-1,-1]
def warp(H,p):
 q=np.c_[p,np.ones(len(p))]@H.T;return q[:,:2]/q[:,2:]
if len(tracks)<8:raise SystemExit(f'Insufficient tracks: {len(tracks)}')
# Deterministic independent holdout. Use only train for robust fit.
test=[t for k,t in enumerate(tracks) if k%4==0];train=[t for k,t in enumerate(tracks) if k%4]
a=np.array([t[1][0] for t in train]);b=np.array([t[1][-1] for t in train]);rng=np.random.default_rng(42);best=None
for _ in range(500):
 try:
  k=rng.choice(len(a),4,replace=False);H=Hfit(a[k],b[k]);err=np.linalg.norm(warp(H,a)-b,axis=1);good=err<3.0
  if best is None or good.sum()>best.sum():best=good
 except (ValueError,np.linalg.LinAlgError,ZeroDivisionError):pass
if best is None or best.sum()<4:raise SystemExit('No consistent planar fit')
H=Hfit(a[best],b[best]);ea=np.linalg.norm(warp(H,a)-b,axis=1)
at=np.array([t[1][0] for t in test]);bt=np.array([t[1][-1] for t in test]);et=np.linalg.norm(warp(H,at)-bt,axis=1)
print(f'survivors {len(tracks)}; train inliers {best.sum()}/{len(train)}; train RMSE {(np.mean(ea[best]**2))**.5:.2f}px; holdout errors {et.round(2)}; RMSE {(np.mean(et**2))**.5:.2f}px')
with open('docs/cat-floor-track.csv','w') as f:
 w=csv.writer(f);w.writerow(['anchor','fit_group','x293_20','y293_20','x293_40','y293_40','pred_x','pred_y','error_px','min_ncc'])
 for label,group in [('train',train),('holdout',test)]:
  for idx,t,q in group:
   pred=warp(H,t[:1])[0];err=np.linalg.norm(pred-t[-1]);w.writerow([idx,label,*t[0],*t[-1],*pred.round(3),round(err,3),round(q,3)])
np.savetxt('docs/cat-floor-homography.txt',H,fmt='%.9f')
im=Image.new('RGB',(640,240))
for j,k in enumerate([i0,i1]):im.paste(Image.open(root/f'{k+1:03}.png'),(j*320,0))
d=ImageDraw.Draw(im)
for label,group in [('train',train),('holdout',test)]:
 for idx,t,q in group:
  col='#5dfa9c' if label=='train' else '#ffc447'
  x,y=t[0];u,v=t[-1]+[320,0]
  for a,b in [(x,y),(u,v)]:d.ellipse((a-2,b-2,a+2,b+2),outline=col,width=1)
  px,py=warp(H,t[:1])[0]+[320,0];d.line((u,v,px,py),fill='#ff7777',width=1)
im.save('build/cat-floor-track.png')

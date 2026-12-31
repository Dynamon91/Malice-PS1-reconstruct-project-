"""Reproduce the v0.50 foreground gap and verify native corrected coverage.

The camera ray/land check is independent of the clipping implementation.
Pixel masks are evaluated only in the known interior grassy bank, rather
than treating every blue pixel in the frame as a defect.
"""
import hashlib, math, re, sys
from pathlib import Path
import numpy as np
from PIL import Image
root=Path(__file__).resolve().parents[1]
# Coordinates copied from the independently existing collision/layout rows.
rows=np.array([[-900,-1080,540],[-550,-1160,640],[-150,-1100,690],[250,-1030,720],[650,-1000,645],[1050,-900,480],[1450,-670,400],[1750,-410,180],[2100,-620,450],[2450,-500,680],[2800,-320,750],[3200,-450,650]],dtype=float)
def countblue(im):
    r,g,b=np.asarray(im,dtype=np.int16).transpose(2,0,1)
    return int(((b>g*1.35)&(b>r*2)&(b>65))[195:240].sum())
if len(sys.argv)>1:
    old=Path(sys.argv[1])
    for fmt in ('exe','cue'):
        assert countblue(Image.open(old/f'camera-{fmt}/day-camera-zoom.ppm').convert('RGB'))==2502
    print('PASS archived v0.50 zoom reproduces 2502 false blue pixels in each format')
for fmt in ('exe','cue'):
    log=(root/f'build/test-camera-{fmt}.log').read_text()
    m=re.search(r'CLIP zoom camera (-?\d+),(-?\d+),(-?\d+) angle=(\d+) clipped=(\d+) ground=(\d+) emitted=(\d+) screen=(\d+)',log)
    assert m,fmt
    ex,ey,ez,angle,near,ground,emit,screen=map(int,m.groups())
    assert (ex,ey,ez,angle)==(199,-360,501,3264) and min(near,ground,emit,screen)>0
    x,y=np.meshgrid(np.arange(320),np.arange(195,240))
    sn=math.sin(angle*math.tau/4096);cs=math.cos(angle*math.tau/4096);cp=3513/4096;sp=2105/4096
    R=np.array([[cs,0,-sn],[-sp*sn,cp,-sp*cs],[cp*sn,sp,cp*cs]])
    rays=np.stack([x-160,y-120,0*x+210],axis=-1)@R
    assert (rays[:,:,1]>0).all()
    p=rays*(-ey/rays[:,:,1])[:,:,None]+[ex,ey,ez]
    z=p[:,:,2];wx=p[:,:,0]
    left=np.interp(z,rows[:,0],rows[:,1]);right=np.interp(z,rows[:,0],rows[:,2])
    margin=float(np.min(np.minimum(wx-left,right-wx)))
    assert z.min()>rows[0,0] and z.max()<rows[-1,0] and margin>100,(fmt,margin)
    im=Image.open(root/f'build/camera-{fmt}/day-camera-zoom.ppm').convert('RGB')
    n=countblue(im);assert n==0,(fmt,n)
    print(f'PASS {fmt}: all 14400 lower-screen rays inside land (min side margin {margin:.0f}); false blue pixels 2502 -> {n}; crossed near plane {near}, ground {ground}, viewport clips {screen}')
    shore=Image.open(root/f'build/camera-{fmt}/day-camera-recovered.ppm').convert('RGB').crop((230,140,310,220))
    assert hashlib.sha256(shore.tobytes()).hexdigest()=='34500a5c43ce7f4e2d2a5d7bf09cbd94cf544775b7d9db49d8cf07e328da7393'
    print(f'PASS {fmt}: real water crop (6400 pixels) byte-identical to v0.50')
    main=(root/f'build/test-{fmt}.log').read_text()
    m=re.search(r'PASS C daylight 600 VBlanks updates (\d+) max polygons (\d+) overflow (\d+)',main)
    assert m,fmt
    updates,polys,overflow=map(int,m.groups())
    assert updates>=150 and overflow==0,(fmt,updates,polys,overflow)
    print(f'PASS {fmt}: daylight benchmark retains {updates}/600 updates, max {polys} polygons, no overflow')

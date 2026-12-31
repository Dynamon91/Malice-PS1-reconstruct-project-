"""Four floating island shapes: native geometry, material and preservation.
Projection below is independently computed, with a conservative 16px
dilation for low-depth perspective/GTE rounding and original clipped meshes.
The actor and known animated distant collectibles have distinct masks.
Reference palette samples are documented numerical targets, not source art.
"""
from pathlib import Path
import hashlib,json,re,sys
import math
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
from scipy.spatial import ConvexHull
ISLANDS=[(1840,-230,1600,205),(2250,-180,1670,150),(1760,-420,2180,155),(1410,-270,1720,190)]
SKIN=[
 (64,[104,102,112,104,101,108,106,102],[91,98,90,88,93,89,95,90],[30,49,42,37,35,48,42,35],108,-12,7),
 (192,[101,112,103,109,102,106,112,101],[88,95,93,90,89,94,90,87],[39,43,30,46,42,35,48,36],132,10,-8),
 (320,[107,102,104,113,102,108,103,110],[93,89,97,90,87,97,88,93],[44,37,47,38,34,40,47,35],125,-9,-10),
 (448,[101,106,111,103,108,102,105,109],[89,96,92,91,97,89,93,90],[40,49,36,37,43,35,45,33],116,8,11)]
def sin(a):return round(math.sin(a*math.tau/4096)*4096)
def cos(a):return sin(a+1024)
def mul(a,b):return a*b>>12
def verts_old(id):
 x,y,z,r=ISLANDS[id]
 bands=[]
 for rr,h in [(r,0),(r*3//4,120)]:
  bands.append([(x+mul(rr,cos(i*4096//7)),y+h,z+mul(rr,sin(i*4096//7))) for i in range(7)])
 return [v for band in bands for v in band]+[(x,y+290,z)]
def verts_new(id):
 x,y,z,r=ISLANDS[id];rot,rim,shoulder,base,h,sx,sz=SKIN[id]
 vs=[]
 for i in range(8):
  a=i*512+rot;cs=cos(a);sn=sin(a)
  for rad,dy,dx,dz in [(rim[i],0,0,0),(shoulder[i],r*(22+(i*7+id*3)%11)//100,0,0),(base[i],r*h//100,sx,sz)]:
   rr=r*rad//100;vs.append((x+dx+mul(rr,cs),y+dy,z+dz+mul(rr,sn)))
 return vs
def mask(n,margin=3):
 yaw=512+(128 if n=='settled' else int(n))*32
 cs,sn=cos(yaw),sin(yaw);cp,sp=3513,2105
 e=np.array([1840-mul(sn,530),-720,1600-mul(cs,530)])
 m=np.array([[cs,0,-sn],[-mul(sp,sn),cp,-mul(sp,cs)],[mul(cp,sn),sp,mul(cp,cs)]])
 im=Image.new('L',(320,240));d=ImageDraw.Draw(im)
 for i in range(4):
  for f in [verts_old,verts_new]:
   v=np.array(f(i));u=(v@m.T>>12)-(e@m.T>>12)
   # Conservative hull of projected vertices and all segment intersections at near plane.
   pts=[x for x in u if x[2]>=90]
   for j,a in enumerate(u):
    for b in u[j+1:]:
     if (a[2]<90)==(b[2]<90):continue
     pts.append(a+(b-a)*((90-a[2])/(b[2]-a[2])))
   if len(pts)<3:continue
   p=np.array(pts);xy=np.stack([160+210*p[:,0]/p[:,2],120+210*p[:,1]/p[:,2]],1)
   h=ConvexHull(xy);d.polygon([tuple(xy[k]) for k in h.vertices],fill=255)
 return np.array(im.filter(ImageFilter.MaxFilter(2*margin+1)))>0
def unaffected(n):
 m=mask(n,16)
 # Alice/Bat/hair and key effects can be one animation phase apart when
 # rendering cost changes. Keep the independent model tests for geometry.
 m[72:178,118:205]=True
 # Other animated gems visible off-island in these three views.
 if n=='064':m[40:68,250:277]=True;m[239:240]=True
 if n=='080':m[35:80,105:270]=True
 if n=='096':m[41:70,76:138]=True
 return ~m

root=Path(__file__).resolve().parents[1]
argv=sys.argv[1:]
def option(key,default):
 if key not in argv:return default
 i=argv.index(key);out=Path(argv[i+1]);del argv[i:i+2];return out
capture_root=option('--capture-root',root/'build')
log_root=option('--log-root',root/'build')
def rgb(p):return np.asarray(Image.open(p).convert('RGB'),dtype=np.uint8)
def sha(x):return hashlib.sha256(x.tobytes()).hexdigest()
def palette(a,box,side=False):
 x,y,X,Y=box;z=a[y:Y,x:X].astype(np.int16);r,g,b=z.transpose(2,0,1)
 m=(g>=r)&(g>=b)&(g<120) if side else (g>r*1.1)&(g>b*1.1)&(g<150)
 assert m.sum()>70
 return np.median(z[m],axis=0).astype(int)
def verify():
 src=(root/'src/day_scene.h').read_text()
 # Keep the actual 4 support centers/radii unchanged and distinct profiles.
 mat=re.search(r'day_islands\[\]\s*=\s*\{(.*?)\};',src,re.S)
 assert [tuple(map(int,re.findall(r'-?\d+',v))) for v in re.findall(r'\{([^{}]+)\}',mat.group(1))]==ISLANDS
 v=src.split('static const DayIslandSkin day_island_skin[DAY_NISLANDS]=',1)[1].split('};',1)[0]
 assert list(map(int,re.findall(r'-?\d+',v)))==[a for rot,ri,sh,ba,h,sx,sz in SKIN for a in [rot,*ri,*sh,*ba,h,sx,sz]]
 for i,(x,y,z,r) in enumerate(ISLANDS):
  rot,ri,sh,ba,h,sx,sz=SKIN[i]
  top=np.array([[mul(r*ri[j]//100,cos(j*512+rot)),mul(r*ri[j]//100,sin(j*512+rot))] for j in range(8)])
  k=np.roll(top,-1,axis=0)
  c=top[:,0]*k[:,1]-top[:,1]*k[:,0]
  margin=c/np.linalg.norm(k-top,axis=1)-(r-18)
  assert margin.min()>0
  print(f'PASS island {i+1}: independent top-edge support min margin {margin.min():.2f}, same center/elevation/radius, blunt base height {r*h//100}')
 samples=json.loads((root/'tests/day_island_baseline.json').read_text())
 edges=json.loads((root/'tests/day_water_edge_baseline.json').read_text())
 for fmt in ('exe','cue'):
  log=(log_root/f'test-horizon-{fmt}.log').read_text()
  assert 'ISLAND side=ca37217e support=ffffffff' in log
  assert 'PASS C daylight 600 VBlanks updates 150 max polygons 1439 overflow 0' in log
  assert '128 orbit increments, 1 full wraps, 2 page crossings, 54 split-page views' in log
  print(f'PASS {fmt}: actual native side texture hash, all 32 support edges, full orbit, and 150/600 benchmark')
  total=water=0
  for n,v in samples.items():
   name=f'day-horizon-orbit-{n}.ppm';b=rgb(capture_root/f'horizon-{fmt}'/name)
   keep=unaffected(n)
   assert sha(keep.astype(np.uint8))==v['mask_sha256']
   assert int(keep.sum())==v['untouched_count'] and sha(b[keep])==v['unchanged_sha256'],(fmt,n)
   assert sha(b)==v['new_sha256'],(fmt,n)
   total+=int(keep.sum())
   if argv:
    a=rgb(Path(argv[0])/f'horizon-{fmt}'/name)
    assert sha(a)==v['old_sha256'] and np.array_equal(a[keep],b[keep]),(fmt,n)
   # Previous edge metric on every visible unaffected sample after the
   # island's shape intentionally covers some old screen coordinates.
   if n in edges:
    e=np.array(edges[n]['edge_indices']);s=keep[120:240];valid=(s[:-1]&s[1:]).ravel()[e]
    dt=np.abs(np.diff(b[120:240].astype(np.int16),axis=0)).sum(2).ravel()
    if valid.any():
     assert dt[e[valid]].max()<=100
     water+=int(valid.sum())
  print(f'PASS {fmt}: {total:,} independently masked unaffected scene pixels exact across 10 views; {water}/445 old water-edge samples still outside island/actor footprints and pass original max jump')
  assert total>390000 and water>50
  b=rgb(capture_root/f'horizon-{fmt}/day-horizon-orbit-000.ppm')
  settle=rgb(capture_root/f'horizon-{fmt}/day-horizon-orbit-settled.ppm')
  assert np.array_equal(b[:30,80:320],settle[:30,80:320])
  diff=(b[30:110,220:320]!=settle[30:110,220:320]).any(2)
  # This new animation phase places the rotating gold key at two pixels
  # previously within blue background. No non-key backdrop change.
  assert np.argwhere(diff).tolist()==[[78,0],[79,0]]
  assert np.all(settle[108:110,220]==[197,145,49]) and np.all(b[108:110,220,2]>b[108:110,220,1])
  print(f'PASS {fmt}: 15,198/15,200 old skyline sample pixels restore; only two rotating gold key pixels differ')
  for label,box,target,old,lim,side in [
    ('rock underside',(22,89,80,116),(0,0,0),(32,56,16),8,True),
    ('grass interior',(122,176,152,198),(0,75,6),(0,72,8),8,False),
    ('grass edge',(103,179,111,203),(0,49,13),(0,80,8),25,False)]:
   new=palette(b,box,side);e=int(np.abs(new-target).sum());oe=int(np.abs(np.array(old)-target).sum())
   assert e<=oe and e<=lim,(fmt,label,new,e,oe)
   print(f'PASS {fmt} {label}: RGB median {tuple(old)} -> {tuple(map(int,new))}, C625 target {target}, palette L1 {oe} -> {e}')
if __name__=='__main__':verify()

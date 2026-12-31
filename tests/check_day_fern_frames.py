"""Native C624–626 island fern, local camera and distant proxy checks.

Source numeric samples compare visible components from different camera
angles, not aligned source frames or original-game-wide fidelity.
"""
from pathlib import Path
import hashlib,json,math,re,sys
import numpy as np
from PIL import Image
from scipy.ndimage import label

root=Path(__file__).resolve().parents[1]
argv=sys.argv[1:]
def option(key,default):
 if key not in argv:return default
 i=argv.index(key);out=Path(argv[i+1]);del argv[i:i+2];return out
capture_root=option('--capture-root',root/'build')
log_root=option('--log-root',root/'build')
def rgb(p):return np.asarray(Image.open(p).convert('RGB'),dtype=np.uint8)
def sha(a):return hashlib.sha256(a.tobytes()).hexdigest()
def comp(a,box,mode):
 x,y,X,Y=box;z=a[y:Y,x:X].astype(np.int16);r,g,b=z.transpose(2,0,1)
 if mode=='red':m=(r>100)&(r>g*1.65)&(r>b*1.6)&(g<110)
 elif mode=='blue':m=(b>r*1.5)&(b>g*1.3)&(b>80)&(g<95)&(r<80)
 else:m=(g>r*1.3)&(g>b*1.3)&(g>20)&(r<80)
 l,n=label(m);cnt=np.bincount(l.ravel());cnt[0]=0;k=cnt.argmax();ys,xs=np.where(l==k)
 return [int(x+xs.min()),int(y+ys.min()),int(x+xs.max()),int(y+ys.max())]
def scene(a,kind):
 if kind=='source':gb=(40,260,390,480);rb=(205,190,302,300);bb=(210,296,300,374);wb=(220,0,370,130)
 elif kind=='old':gb=(65,130,265,240);rb=(123,65,194,136);bb=(126,128,189,180);wb=(110,0,185,65)
 else:gb=(65,130,265,240);rb=(113,50,203,136);bb=(120,125,194,180);wb=(110,0,185,65)
 R=comp(a,rb,'red');B=comp(a,bb,'blue');G=comp(a,gb,'green')
 x,y,X,Y=wb;z=a[y:Y,x:X].astype(np.int16);r,g,b=z.transpose(2,0,1)
 warm=(r>40)&(g>25)&(b<50)&(r>g*.75)
 return dict(cap_width=G[2]-G[0]+1,cap_height=G[3]-G[1]+1,actor_height=B[3]-R[1]+1,warm=int(warm.sum()))
def sprout(a):
 z=a[143:180,103:143].astype(np.int16);r,g,b=z.transpose(2,0,1)
 return dict(dark=int(((g>=r)&(g>=b)&(g<40)).sum()),pale=int(((g>95)&(g>r*1.3)&(g>b*1.3)).sum()))
def redmask(a):
 r,g,b=a.astype(np.int16).transpose(2,0,1);z=(r>100)&(r>g*2)&(g<80)&(b<70);z[130:]=False;z[:,:100]=False;z[:,230:]=False
 return z
def verify():
 src=(root/'src/day_scene.h').read_text()
 form=src.split('static const DayFernPatch day_fern_patches[]=',1)[1].split('};',1)[0]
 p=[list(map(int,re.findall(r'-?\d+',v))) for v in re.findall(r'\{([^{}]+)\}',form)]
 assert len(p)==5
 cap=[205,150,155,190]
 for i,(id,dx,dz,scale,seed) in enumerate(p):
  margin=cap[id]-18-math.hypot(dx,dz)-1.25*scale
  assert margin>20
  print(f'PASS patch {i+1}: conservative footprint inside unchanged island {id+1}, margin {margin:.1f} units')
 v=json.loads((root/'tests/day_fern_baseline.json').read_text())
 ref=v['source']
 for fmt in ('exe','cue'):
  base=capture_root/f'horizon-{fmt}';log=(log_root/f'test-horizon-{fmt}.log').read_text()
  assert 'FERNS landing mask=f polys=126 far=0 camera=1560,-730,1320' in log
  assert 'FERNS orbit union=1f max=142 far=0' in log
  assert 'HAZE orbit 79 shore views, 49 open views, max 3 forms, max polygons 507' in log
  assert 'PASS C daylight 600 VBlanks updates 150 max polygons 1437 overflow 0' in log
  assert 'HAZE transition 47 updates maximum step 127 of 4096, max polygons 1214' in log
  assert 'FLY 74 distinct update samples, eight phase bins, tip -292..236 span 8..568 max polygons 52, exact grip' in log
  assert 'ISLAND side=ca37217e support=ffffffff' in log
  print(f'PASS {fmt}: all five patches submitted over orbit, zero unsupported distant bark proxies, old support/flight/haze intact')
  b=rgb(base/'day-island-land.ppm');new=scene(b,'new');old=v['old']
  assert sha(b)==v['new_sha256'] and new==v['new']
  if len(argv)>0:
   a=rgb(Path(argv[0])/f'horizon-{fmt}/day-island-land.ppm')
   assert sha(a)==v['old_sha256'] and scene(a,'old')==old
  for k in ('cap_width','cap_height','actor_height'):
   t=ref[k]/2
   assert abs(new[k]-t)<abs(old[k]-t)
   print(f'PASS {fmt} projected {k}: {old[k]} -> {new[k]} native px; C625 normalized sample {t:.1f}')
  assert new['warm']<old['warm']*.02 and ref['warm']==0
  print(f'PASS {fmt}: selected unsupported warm bark pixels {old["warm"]} -> {new["warm"]}; reference {ref["warm"]}')
  z=b[143:180,103:143]
  assert sha(z)==v['fern']['final_crop_sha'] and sprout(b)==v['fern']['new']
  if len(argv)>1:
   a=rgb(Path(argv[1]));assert sha(a)==v['fern']['diagnostic_sha']
   d=(a[143:180,103:143]!=z).any(2);ys,xs=np.where(d)
   assert int(d.sum())==v['fern']['changed'] and [int(np.ptp(xs)+1),int(np.ptp(ys)+1)]==v['fern']['bbox']
   assert sprout(a)==v['fern']['old']
  assert v['fern']['changed']>100 and v['fern']['new']['pale']>v['fern']['old']['pale'] and v['fern']['new']['dark']>v['fern']['old']['dark']
  print(f'PASS {fmt}: controlled no-fern diagnostic difference {v["fern"]["changed"]} pixels, {v["fern"]["bbox"][0]}×{v["fern"]["bbox"][1]} main rosette; dark/pale leaf contrast increases')
  n=0
  for name,s in v['shore'].items():
   b=rgb(base/name)
   assert sha(b[180:])==s
   if len(argv)>0:assert np.array_equal(b[180:],rgb(Path(argv[0])/f'horizon-{fmt}'/name)[180:])
   n+=b[180:].shape[0]*b.shape[1]
  assert n==96000
  print(f'PASS {fmt}: 96,000 unaffected lower coastal pixels exact')
  n=0
  for name,s in v['flyer'].items():
   b=rgb(base/name);m=redmask(b)
   assert sha(m.astype(np.uint8))==s['mask_sha'] and sha(b[m])==s['rgb_sha'] and m.sum()==s['count']
   if len(argv)>0:
    a=rgb(Path(argv[0])/f'horizon-{fmt}'/name)
    assert np.array_equal(redmask(a),m) and np.array_equal(a[m],b[m])
   n+=int(m.sum())
  assert n==5764
  print(f'PASS {fmt}: 5,764 scarlet model pixels byte-identical across eight actual flyer phases')
if __name__=='__main__':verify()

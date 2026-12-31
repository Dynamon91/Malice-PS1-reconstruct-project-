"""C613–623 flyer: native geometry/phase, material and preservation tests."""
from pathlib import Path
import hashlib,json,re,sys
import numpy as np
from PIL import Image
from scipy.ndimage import label

root=Path(__file__).resolve().parents[1]
argv=sys.argv[1:]
def option(key,default):
 if key not in argv:return default
 i=argv.index(key);out=Path(argv[i+1]);del argv[i:i+2];return out
# Later intended camera/terrain work uses this exact historical test
# against archived verified frames, never weaker pixel thresholds.
capture_root=option('--capture-root',root/'build')
log_root=option('--log-root',root/'build')
def rgb(p):return np.asarray(Image.open(p).convert('RGB'),dtype=np.uint8)
def sha(a):return hashlib.sha256(a.tobytes()).hexdigest()
def head(a,box=(135,12,180,80)):
 x,y,X,Y=box;z=a[y:Y,x:X];r,g,b=z.astype(np.int16).transpose(2,0,1)
 m=(r>100)&(g>75)&(r>=g*.9)&(g>b*1.7)&(b<85)
 l,n=label(m);cnt=np.bincount(l.ravel());cnt[0]=0;k=cnt.argmax();ys,xs=np.where(l==k)
 return dict(pixels=int(len(xs)),width=int(xs.max()-xs.min()+1),height=int(ys.max()-ys.min()+1),colors=int(len(np.unique(z[l==k],axis=0))),rgb=list(map(int,np.median(z[l==k],axis=0))))
def texture_hash():
 out=np.zeros((32,64),dtype=np.uint16)
 for y in range(32):
  for x in range(64):
   u=x&15;t=x>>4;n=((x*213+y*97+x*y*59)^(x*49+y*173))&3
   if t==0:r,g,b=24+(4 if u<8 else 0)+n,2+(31-y)//11,1+n//2
   elif t==1:r,g,b=13+u//3+n+(4 if y<9 else 0),2+n//2,1+n//2
   elif t==2:
    if y<5:r,g,b=28+n,3+n,1
    else:
     r,g,b=25+n+(2 if u>4 else 0),18+n+(5 if u>4 else 0),1+n//2
     if u<4:r,g,b=17+n,18+n,2
   elif (u//3)&1:r,g,b=28+n,18+n+(31-y)//10,1
   else:r,g,b=26+n,6+n+(31-y)//12,1
   r,g,b=[max(1,min(31,v)) for v in (r,g,b)];out[y,x]=r|(g<<5)|(b<<10)
 h=2166136261
 for b in out.astype('<u2').tobytes():h=((h^b)*16777619)&0xffffffff
 assert h==0xb85f9dfc
 print('PASS native 64x32 RGB555 swatches (four independent scarlet/burgundy/gold/striped panels), FNV b85f9dfc')
def verify():
 texture_hash()
 samples=json.loads((root/'tests/day_flyer_baseline.json').read_text())
 ref=samples['source_head']
 ref_aspect=ref['height']/ref['width'];err=lambda v:int(np.abs(np.array(v['rgb'])-ref['rgb']).sum())
 for fmt in ('exe','cue'):
  log=(log_root/f'test-horizon-{fmt}.log').read_text();base=capture_root/f'horizon-{fmt}'
  assert 'PASS C daylight 600 VBlanks updates 150 max polygons 1437 overflow 0' in log
  assert 'HAZE transition 47 updates maximum step 127 of 4096, max polygons 1215' in log
  assert 'HAZE orbit 79 shore views, 49 open views, max 3 forms, max polygons 522' in log
  m=re.search(r'FLY (\d+) distinct update samples, eight phase bins, tip (-?\d+)\.\.(-?\d+) span (\d+)\.\.(\d+) max polygons (\d+), exact grip',log)
  assert m and list(map(int,m.groups()))==[74,-292,236,8,568,52]
  p=re.findall(r'FLY pose (\d+) phase=(\d+) tip=(-?\d+) span=(\d+) polys=(\d+) grip=(\d+) wings=(\d+) hash=([0-9a-f]+)',log)
  assert len(p)==8 and sorted(int(x[0]) for x in p)==list(range(8))
  imgs=[]
  for bin,phase,tip,span,polys,grip,wings,h in p:
   assert int(phase)//512==int(bin) and grip=='0' and wings=='3' and h=='b85f9dfc' and int(polys)<=52
   a=rgb(base/f'day-fly-pose-{bin}.ppm');assert sha(a)==samples['poses'][bin]
   r,g,b=a.astype(np.int16).transpose(2,0,1);red=(r>100)&(r>g*2)&(g<80)&(b<70);red[130:]=False
   imgs.append(sha(red.astype(np.uint8)))
  assert len(set(imgs))==8
  print(f'PASS {fmt}: 74 observed native model updates, 8 distinct rendered wing phases; tips -292..236, span 8..568; exact left-hand grip every sample, max 52 flyer polygons')
  total=0
  for n,s in samples['backdrop'].items():
   b=rgb(base/n)
   keep=np.concatenate([b[:,:90],b[:,245:]],axis=1)
   assert sha(keep)==s['sha256']
   if argv:
    a=rgb(Path(argv[0])/f'horizon-{fmt}'/n)
    assert np.array_equal(a[:,:90],b[:,:90]) and np.array_equal(a[:,245:],b[:,245:])
   total+=keep.shape[0]*keep.shape[1]
  assert total==198000
  print(f'PASS {fmt}: 198,000 unaffected left/right backdrop pixels exact in invitation, flight and touchdown captures')
  for n,s in samples['head'].items():
   b=rgb(base/n);v=head(b);old=s['old']
   assert v==s['new'] and sha(b)==s['new_sha256']
   if argv:
    a=rgb(Path(argv[0])/f'horizon-{fmt}'/n)
    assert sha(a)==s['old_sha256'] and head(a)==old
   assert v['colors']>=40 and v['colors']>=old['colors']*3
   assert abs(v['height']/v['width']-ref_aspect)<abs(old['height']/old['width']-ref_aspect)
   assert err(v)<err(old)
   print(f'PASS {fmt} {n}: gold head component {old["width"]}x{old["height"]} -> {v["width"]}x{v["height"]} (sample C618.5 {ref["width"]}x{ref["height"]}); native shades {old["colors"]} -> {v["colors"]}; palette L1 {err(old)} -> {err(v)}')
if __name__=='__main__':verify()

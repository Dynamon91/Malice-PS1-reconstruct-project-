"""Native dialogue composition, real blend, matched control states and camera recovery."""
from pathlib import Path
import numpy as np,re,json,argparse
from PIL import Image
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path);p.add_argument('no_band',type=Path);p.add_argument('no_cat',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-frame',type=Path,default=None)
p.add_argument('--no-cache',type=Path,default=None)
a=p.parse_args()
root=Path(__file__).resolve().parents[1]
def rgb(p):return np.array(Image.open(p).convert('RGB')).astype(np.int32)
def fr(rr,fmt,n):return rgb(rr/f'witchpath-{fmt}'/f'witchpath-{n}.ppm')
def trace(rr,fmt):return (rr/f'witchpath-{fmt}/trace.log').read_text()
def bbox(m):
 y,x=np.where(m);return [int(x.min()),int(y.min()),int(x.max()),int(y.max())]
def red(f,z):
 r,g,b=f.transpose(2,0,1);m=(r>60)&(r>g*1.6)&(r>b*1.5)&(g<100)
 x,y,X,Y=z;m[:y]=False;m[Y:]=False;m[:,:x]=False;m[:,X:]=False;return m
def marker(f):
 r,g,b=f.transpose(2,0,1)
 m=((r>140)&(g<75)&(b<60))|((r>150)&(g>145)&(b>145)&(abs(r-g)<45)&(abs(r-b)<70))
 m[:70]=False;m[:,:55]=False;m[:,265:]=False;return m
def wpath(s):return [x.split() for x in s.splitlines() if x.startswith('WPATH ')]
def state(x):return x[:2]+x[4:-2]
ref=json.loads((root/'tests/witch_dialog_reference.json').read_text())
if a.source_frame:
 f=np.array(Image.open(a.source_frame).convert('RGB').resize((320,240),Image.Resampling.LANCZOS)).astype(int)
 m=red(f,ref['source_box'])
 assert m.sum()==ref['red_pixels'] and m[150:225].sum()==ref['red_band_pixels'] and bbox(m)==ref['red_bbox']
for fmt in ('exe','cue'):
 o,n=[trace(rr,fmt) for rr in (a.baseline,a.capture_root)]
 w1,w2=wpath(o),wpath(n);assert len(w1)==len(w2)==7
 assert [state(x) for x in w1]==[state(x) for x in w2]
 assert [x[:-2] for x in w1[:3]]==[x[:-2] for x in w2[:3]]
 assert [x for x in o.splitlines() if x.startswith('WITCHCAM ')]==[x for x in n.splitlines() if x.startswith('WITCHCAM ')]
 assert 'PASS C witch 600 VBlanks, updates 300 max polygons 1274 overflow 0' in n
 print(f'PASS {fmt}: seven state/control samples and ten free camera rays exact; first three animation phases exact; 300/600, zero overflow')
 old,new,nb,nc=[fr(rr,fmt,'dialog') for rr in (a.baseline,a.capture_root,a.no_band,a.no_cat)]
 for d in (a.no_band,a.no_cat):
  assert [x[:-2] for x in wpath(trace(d,fmt))]==[x[:-2] for x in w2[:2]]
  assert np.array_equal(fr(d,fmt,'approach'),fr(a.capture_root,fmt,'approach'))
 assert np.array_equal(fr(a.baseline,fmt,'approach'),fr(a.capture_root,fmt,'approach'))
 if a.no_cache:
  assert np.array_equal(fr(a.no_cache,fmt,'dialog'),new)
  assert np.array_equal(fr(a.no_cache,fmt,'approach'),fr(a.capture_root,fmt,'approach'))
  print(f'PASS {fmt}: independent uncached renderer gives identical native locked dialogue and approach')
 print(f'PASS {fmt}: two diagnostics at exact root and phase; free approach image pixel-identical')
 m=(new!=nc).any(2);assert m.sum()==3648 and bbox(m)==[138,116,203,223] and m[150:225].sum()==2710
 assert not m[0].any() and not m[-1].any() and not m[:,0].any() and not m[:,-1].any()
 print(f'PASS {fmt}: actual native no-cat isolation 3648 feline pixels, 2710 visible inside subtitle band, no viewport edge contact')
 om,nm=[red(f,ref['native_box']) for f in (old,new)]
 assert (om.sum(),nm.sum())==(307,1259) and (om[150:225].sum(),nm[150:225].sum())==(0,675)
 assert abs(nm.sum()-ref['red_pixels'])<abs(om.sum()-ref['red_pixels'])
 assert abs(nm[150:225].sum()-ref['red_band_pixels'])<abs(om[150:225].sum()-ref['red_band_pixels'])
 print(f'PASS {fmt}: local source-selected red pixels 307 -> 1259 (reference 4105); under band 0 -> 675 (reference 3282)')
 d=(new!=nb).any(2);assert d.sum()==20759 and bbox(d)==[0,150,319,224]
 z=nb[150:225]>>3;y=new[150:225]>>3
 half=(y==z//2).all(2);same=(y==z).all(2)
 assert (half|same).all() and int(half.sum())==21939 and int(same.sum())==3241
 print(f'PASS {fmt}: all 24000 panel pixels exactly half in RGB555 or unchanged glyph/prompt pixels; 20759 affected, outside exact')
 k=0
 for name in ('dialog','items','circle','square'):
  o1,n1=[fr(rr,fmt,name) for rr in (a.baseline,a.capture_root)]
  t=o1[155:211,25:281];m=(t!=0).any(2);assert np.array_equal(t[m],n1[155:211,25:281][m]);k+=int(m.sum())
  r,g,b=n1.transpose(2,0,1)
  m=((r>60)&(r>g*1.6)&(r>b*1.5)&(g<100))|((r>120)&(g>120)&(b>120)&(b>r*.8))
  m[:115]=False;m[:,:120]=False;m[:,255:]=False;assert not m[239].any()
 assert k==12098
 print(f'PASS {fmt}: 12098 existing glyph RGB pixels exact across four sampled conversation pages; no selected feline edges')
 count=[];changed=[]
 for name in [f'camera-{i}' for i in range(8)]+['camera-zoom']:
  old,new=[fr(rr,fmt,name) for rr in (a.baseline,a.capture_root)]
  count.append(int(marker(new).sum()));changed.append(int((old!=new).any(2).sum()))
 assert count==[2319,2323,2665,2328,2375,2388,2618,2289,2905]
 assert changed==[1478,1316,571,361,693,1042,938,1977,1726]
 print(f'PASS {fmt}: all nine free doorway views retain {min(count)}..{max(count)} selected actor pixels, old camera rays exact; >=74823 other pixels exact per frame despite changed idle phase')
 for direction,side in [('left',-1),('right',1)]:
  rr=a.capture_root/f'witch-entry/{direction}-{fmt}'
  s=(rr/'trace.log').read_text()
  assert f'WDIALOG SIDE {side} root {side*209} 0 6108 eye {side*209+15} -330 5698 page 1 heading 1024' in s
  assert 'WDIALOG SIDE benchmark 300 updates' in s and 'overflow 0' in s
  f=rgb(rr/'view.ppm');r,g,b=f.transpose(2,0,1)
  m=((r>60)&(r>g*1.6)&(r>b*1.5)&(g<100))|((r>120)&(g>120)&(b>120)&(b>r*.8))
  m[:115]=False;m[:,:120]=False;m[:,255:]=False;assert m.sum()>500 and not m[239].any()
 print(f'PASS {fmt}: both lateral entries (±209) follow their root, preserve input lock and 300/600, no selected feline bottom edge')
 idle=a.capture_root/f'witch-idle-{fmt}'
 frames=list(sorted(idle.glob('witchdialog-idle-*.ppm')));assert len(frames)==32
 records=[x.split() for x in (idle/'trace.log').read_text().splitlines() if x.startswith('WDIALOG IDLE ')]
 assert len(records)==32 and all(x[5:]==records[0][5:] for x in records)
 assert np.all(np.diff([int(x[4]) for x in records])==8)
 maxy=0
 for f in frames:
  im=rgb(f);r,g,b=im.transpose(2,0,1)
  m=((r>60)&(r>g*1.6)&(r>b*1.5)&(g<100))|((r>120)&(g>120)&(b>120)&(b>r*.8))
  m[:115]=False;m[:,:120]=False;m[:,255:]=False
  assert m.any() and not m[239].any()
  maxy=max(maxy,int(np.nonzero(m)[0].max()))
  assert np.array_equal(im,rgb(a.capture_root/f'witch-idle-{"cue" if fmt=="exe" else "exe"}'/f.name))
 assert maxy==229
 print(f'PASS {fmt}: 32 actual idle samples at 8-update spacing, same root, max selected feline y229, no lower edge')
 total=0
 for mode in ('catframe','catmodel','catground','cattrunk','catreplay','forestreplay'):
  for f in (a.baseline/f'{mode}-{fmt}').glob('*.ppm'):
   assert np.array_equal(rgb(f),rgb(a.capture_root/f'{mode}-{fmt}'/f.name)),f
   total+=1
 assert total==76
 print(f'PASS {fmt}: all 76 earlier cat/forest captures exact')
for mode in ('witchpath','witchactor'):
 for f in (a.capture_root/f'{mode}-exe').glob('*.ppm'):
  assert np.array_equal(rgb(f),rgb(a.capture_root/f'{mode}-cue'/f.name)),f
for d in ('left','right'):
 assert np.array_equal(rgb(a.capture_root/f'witch-entry/{d}-exe/view.ppm'),rgb(a.capture_root/f'witch-entry/{d}-cue/view.ppm'))
print('PASS all current path, gesture and lateral views EXE/CUE identical')

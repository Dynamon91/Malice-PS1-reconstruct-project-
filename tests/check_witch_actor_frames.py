"""C350/377 witch model and native actor-removed diagnostic checks."""
from pathlib import Path
import numpy as np,re,json,hashlib,argparse
from PIL import Image
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path);p.add_argument('old_diag',type=Path);p.add_argument('new_diag',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-root',type=Path,default=None)
p.add_argument('--atlas',type=Path,default=Path('src/cat_textures.h'))
a=p.parse_args()
root=Path(__file__).resolve().parents[1]
def rgb(p):return np.array(Image.open(p).convert('RGB')).astype(np.int32)
def cut(rr,fmt,n):return rgb(rr/f'witchpath-{fmt}'/f'witchpath-{n}.ppm')
def trace(rr,fmt,mode='witchpath'):return (rr/f'{mode}-{fmt}/trace.log').read_text()
def marker(f):
 r,g,b=f.transpose(2,0,1)
 return ((r>140)&(g<75)&(b<60))|((r>150)&(g>145)&(b>145)&(abs(r-g)<45)&(abs(r-b)<70))
def styles(f,kind):
 r,g,b=f.transpose(2,0,1)
 if kind=='indigo':return (b>r*1.4)&(b>g*1.3)&(b>=18)
 if kind=='warm':return (r>55)&(g>38)&(r>b*1.2)&(g>b*1.05)
 if kind=='cyan':return (g>80)&(b>90)&(r<g*.65)&(g>r*1.6)
 raise ValueError(kind)
def box(m):
 y,x=np.where(m);return (int(x.min()),int(y.min()),int(x.max()),int(y.max()))
def dims(m):
 x,y,X,Y=box(m);return (X-x+1,Y-y+1)
def wpath(s):return [tuple(x.split()[:-1]) for x in s.splitlines() if x.startswith('WPATH ')]
def cam(s):return [x for x in s.splitlines() if x.startswith('WITCHCAM ')]
ref=json.loads((root/'tests/witch_actor_reference.json').read_text())
for fmt in ('exe','cue'):
 o,n=[trace(r,fmt) for r in (a.baseline,a.capture_root)]
 assert len(wpath(o))==len(wpath(n))==7 and wpath(o)==wpath(n)
 assert len(cam(o))==len(cam(n))==10 and cam(o)==cam(n)
 assert 'PASS C witch 600 VBlanks, updates 300 max polygons 1362 overflow 0' in n
 print(f'PASS {fmt}: seven pose/phase states and ten prior camera rays exact; witch 300/600, zero overflow')
 for name in ('approach','dialog'):
  old,od,new,nd=[cut(r,fmt,name) for r in (a.baseline,a.old_diag,a.capture_root,a.new_diag)]
  assert np.array_equal(od,nd)
  om=(old!=od).any(2);nm=(new!=nd).any(2);ch=(old!=new).any(2)
  assert not ch[~(om|nm)].any()
  for full,diag in ((o,trace(a.old_diag,fmt)),(n,trace(a.new_diag,fmt))):
   assert wpath(full)[:2]==wpath(diag)
  print(f'PASS {fmt} {name}: old/new no-actor world exact; changes confined to actor mask {int(om.sum())}->{int(nm.sum())} pixels')
  if name=='dialog':
   assert dims(om)==(24,32) and dims(nm)==(25,44)
   target=ref['stationary_height_native_approx']
   assert abs(dims(nm)[1]-target)<abs(dims(om)[1]-target)
   print(f'PASS {fmt}: stationary silhouette height 32 -> 44 pixels, reference C350 annotated ~{target} native px')
   for zone in ref['colors']:
    typ=zone['kind'];src=np.array(zone['mean_rgb'])
    if a.source_root:
     x,y,X,Y=zone['box'];q=rgb(a.source_root/zone['frame'])[y:Y,x:X];m=styles(q,typ)
     assert int(m.sum())==zone['count'] and np.allclose(q[m].mean(0),src,atol=1e-8)
    m=om&styles(old,typ);k=nm&styles(new,typ)
    if typ=='cyan':
     assert m.sum()==0 and k.sum()>=2
     print(f'PASS {fmt}: visible cyan eye accents 0 -> {int(k.sum())} native pixels')
    else:
     e1=np.linalg.norm(old[m].mean(0)-src);e2=np.linalg.norm(new[k].mean(0)-src)
     assert e2<e1
     print(f'PASS {fmt} {typ}: local mean RGB distance {e1:.2f} -> {e2:.2f}')
 total=0
 for name in [f'camera-{i}' for i in range(8)]+['camera-zoom']:
  old,new=[cut(r,fmt,name) for r in (a.baseline,a.capture_root)]
  m=marker(old);m[:70]=False;m[:,:55]=False;m[:,265:]=False
  assert m.sum()>=2000 and np.array_equal(old[m],new[m]);total+=int(m.sum())
 assert total==22287
 print(f'PASS {fmt}: {total} prior colored cat/scene marker pixels exact in nine camera views')
 root0=None;vframes=[];hands=[];digests=[]
 for line in trace(a.capture_root,fmt,'witchactor').splitlines():
  if line.startswith('WACTOR '):
   data=line.split();vframes.append(int(data[3]));state=data[5:13]
   if root0 is None:root0=state
   assert state==root0
 assert len(vframes)==12 and np.all(np.diff(vframes)==12) and root0==['297','0','6361','yaw','0','page','0','polys']
 diagstates=[x.split()[5:13] for x in trace(a.new_diag,fmt,'witchactor').splitlines() if x.startswith('WACTOR ')]
 assert len(diagstates)==12 and all(x==root0 for x in diagstates)
 for i in range(12):
  name=f'witchactor-{i:02}.ppm';f=rgb(a.capture_root/f'witchactor-{fmt}'/name);d=rgb(a.new_diag/f'witchactor-{fmt}'/name)
  assert np.array_equal(f,rgb(a.capture_root/f'witchactor-{"cue" if fmt=="exe" else "exe"}'/name))
  # No-actor diagnostic changes global animation phase; use only the
  # right hand region entirely outside the cat. Camera and root fixed.
  r,g,b=f.transpose(2,0,1);m=(f!=d).any(2)&(r>55)&(g>40)&(r>b*1.15)&(g>b*.95)&(r<200)&(g>r*.55)
  m[:47]=False;m[84:]=False;m[:,:212]=False;m[:,260:]=False
  if m.any():hands.append(box(m))
  digests.append(hashlib.sha256(f[:84,196:260].astype(np.uint8).tobytes()).hexdigest())
 assert len(set(digests))==12 and len(hands)==11
 assert min(x[2] for x in hands)==224 and max(x[2] for x in hands)==247
 assert min(x[1] for x in hands)==59 and max(x[3] for x in hands)==76
 print(f'PASS {fmt}: 12 distinct live gesture crops, 11 visible right-hand accents, longitudinal extent 224..247 and height 59..76; constant player root')
 total=0
 for mode in ('catframe','catmodel','catground','cattrunk','catreplay','forestreplay'):
  for f in (a.baseline/f'{mode}-{fmt}').glob('*.ppm'):
   assert np.array_equal(rgb(f),rgb(a.capture_root/f'{mode}-{fmt}'/f.name)),f
   total+=1
 assert total==76
 print(f'PASS {fmt}: all 76 earlier cat/forest captures exact')
for mode,num in (('witchpath',16),('witchactor',12)):
 files=list((a.capture_root/f'{mode}-exe').glob('*.ppm'));assert len(files)==num
 for f in files:
  assert np.array_equal(rgb(f),rgb(a.capture_root/f'{mode}-cue'/f.name)),f
print('PASS all current witch path and gesture views EXE/CUE identical')
for fmt in ('exe','cue'):
 old=root/f'evidence/v065-day-live-baseline/horizon-{fmt}'
 frames=list(old.glob('*.ppm'));assert len(frames)==26
 assert all(np.array_equal(rgb(p),rgb(a.capture_root/f'horizon-{fmt}'/p.name)) for p in frames)
 print(f'PASS {fmt}: all 26 later daylight horizon/flight captures pixel-identical to v0.65')
# House material source is independently preserved byte-for-byte.
s=a.atlas.read_bytes()
assert s==(root/'evidence/v065-house-source/cat_textures.h').read_bytes()
print('PASS v0.65 entire cat/house texture atlas byte-identical')

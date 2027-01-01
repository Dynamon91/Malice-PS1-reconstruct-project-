"""Fresh native tail-only geometry proof, not a reconstruction fidelity score.
Provide independently rebuilt opaque-tail marker guests for both revisions.
Optional --source44760 is the authorized C447.60 still rescaled to 640x480.
"""
from pathlib import Path
import argparse,hashlib,math,re,subprocess,tempfile
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for n in ('baseline','candidate','marker_old','marker_new'):p.add_argument(n,type=Path)
p.add_argument('--source44760',type=Path);a=p.parse_args()
def sources(r):return {f.name:hashlib.sha256(f.read_bytes()).digest()for f in(r/'src').iterdir()if f.is_file()}
b,c=map(sources,(a.baseline,a.candidate))
assert c.keys()-b.keys()=={'cat_tail_mesh.h'} and not b.keys()-c.keys()
assert {n for n in b if b[n]!=c[n]}=={'cat_scene.h'}
assert (a.baseline/'tests/psx_harness.c').read_bytes()==(a.candidate/'tests/psx_harness.c').read_bytes()
for base,mark in [(a.baseline,a.marker_old),(a.candidate,a.marker_new)]:
 x,y=map(sources,(base,mark));assert x.keys()==y.keys()
 assert {n for n in x if x[n]!=y[n]}=={'cat_scene.h','cat_tail_texture.h'}
 cap='{0xc94010,0xe5d6e1,0xdac6d5,0xa8320c,0x97270b,0xc13e10,0xe14a13,0xc83a0e}'
 assert (base/'src/cat_scene.h').read_text().replace(cap,'{'+','.join(['0xff00ff']*8)+'}')==(mark/'src/cat_scene.h').read_text()
 assert (mark/'src/cat_tail_texture.h').read_text()=='/* Diagnostic only: opaque magenta tail marker. */\nstatic const uint16_t cat_tail_tex_rle[]={0x9000,0x7c1f};\n'
with tempfile.TemporaryDirectory()as d:
 q=Path(d);(q/'src').mkdir();subprocess.run(['python',str((a.candidate/'tools/make_cat_tail_mesh.py').resolve())],cwd=q,check=True)
 assert (q/'src/cat_tail_mesh.h').read_bytes()==(a.candidate/'src/cat_tail_mesh.h').read_bytes()
v=[tuple(map(int,m))for m in re.findall(r'\{(-?\d+),(-?\d+),(-?\d+)\}',(a.candidate/'src/cat_tail_mesh.h').read_text())]
assert len(v)==57
rows=np.array(v[:56]).reshape(7,8,3)
assert np.all(np.diff(rows[:,:,2],axis=0)>0)
oldroot=np.array([(17*x>>12,-43+(18*y>>12),42)for x,y in zip((4096,2896,0,-2896,-4096,-2896,0,2896),(0,2896,4096,2896,0,-2896,-4096,-2896))])
assert np.array_equal(rows[-1],oldroot)
# Conservative bound under gait flex, bob, tail-joint pitch/yaw and body flip.
# Fixed-point rotation/dot rounding allowance 8 units.
bound=0
for j,row in enumerate(rows):
 f=math.ceil(39*abs(math.sin((6-j)*320*2*math.pi/4096)))+1
 bound=max(bound,max(math.sqrt((abs(int(x))+f)**2+(abs(int(y)+43)+5)**2+(int(z)-30)**2)for x,y,z in row)+math.hypot(29,30)+8)
x,y,z=v[-1];bound=max(bound,math.sqrt(x*x+(y+43)**2+(z-30)**2)+math.hypot(29,30)+8)
assert bound<345
print(f'PASS deterministic 56 ring vertices plus cap; longitudinal order exact, root ring exact, conservative articulated radius {bound:.2f}<345; all other model materials and gameplay source unchanged')
def img(f):return np.array(Image.open(f).convert('RGB')).astype(int)
def mask(ar):
 r,g,b=ar.transpose(2,0,1);return (r>180)&(b>180)&(g<70)
def lines(d,tag):return [l for l in(d/'trace.log').read_text().splitlines()if l.startswith(tag)]
def norm(s):return re.sub(r'polys \d+','polys <work>',s)
def pixels(x,y):
 names={f.name for f in x.glob('*.ppm')};assert names=={f.name for f in y.glob('*.ppm')}
 return len(names),{n:k for n in sorted(names)if(k:=int(np.any(img(x/n)!=img(y/n),axis=2).sum()))}
expect=[('catmodel','CATMODEL ',8,16515,6),('catframe','CATFRAME ',52,130039,45),('pondjump','PONDJUMP ',23,55427,0),('pondjump-side','PONDJUMP ',23,44995,0)]
for fmt in ('exe','cue'):
 for root in(a.baseline,a.candidate):assert sum(l.startswith('PASS')for l in(root/'build'/f'test-{fmt}.log').read_text().splitlines())==240
 for mode,tag,num,want,work in expect:
  d=[r/'build'/f'{mode}-{f}'for r,f in [(a.baseline,fmt),(a.candidate,fmt),(a.marker_old,'exe'),(a.marker_new,'exe')]]
  names={f.name for f in d[0].glob('*.ppm')};assert len(names)==num and all({f.name for f in q.glob('*.ppm')}==names for q in d)
  total=0
  for n in names:
   old,new,mark0,mark1=[img(q/n)for q in d];diff=np.any(old!=new,axis=2)
   m0,m1=mask(mark0),mask(mark1)
   assert diff.any() and not np.any(diff&~(m0|m1)),(mode,n)
   for m in (m0,m1):assert not(m[0,:].any()or m[-1,:].any()or m[:,0].any()or m[:,-1].any()),(mode,n)
   total+=int(diff.sum())
  assert total==want
  t=[lines(q,tag)for q in d];assert all(len(x)==num for x in t)
  assert all([norm(s)for s in x]==[norm(s)for s in t[0]]for x in t)
  assert sum(u!=v for u,v in zip(t[0],t[1]))==work
  if fmt=='cue':
   for root in(a.baseline,a.candidate):assert pixels(root/'build'/f'{mode}-exe',root/'build'/f'{mode}-cue')==(num,{})
 print(f'PASS {fmt}: 106 actual normal camera/orbit/action/pond images, 246976 changed tail-marker pixels only, zero marker edge contact, 106 normalized state records exact (51 polygon-work samples), 240 controller checks')
 for mode,tag in [('dayfoeloop','DAYFOELOOP '),('daylateleaves','DAYLATELEAVES ')]:
  x,y=[r/'build'/f'{mode}-{fmt}'for r in(a.baseline,a.candidate)]
  assert pixels(x,y)==(32,{})
  u,v=lines(x,tag),lines(y,tag);assert len(u)==len(v)==256 and u==v
 x,y=[r/'build'/f'catgait-after-{fmt}'for r in(a.baseline,a.candidate)]
 assert lines(x,'CATGAIT ')==lines(y,'CATGAIT ') and len(lines(x,'CATGAIT '))==3
 # Preserve measured rates for all five VBlank benchmarks.
 logs=[(r/'build'/f'test-{fmt}.log').read_text()for r in(a.baseline,a.candidate)]
 rate=[]
 for text in logs:
  l=[v for v in text.splitlines()if '600 VBlanks' in v]
  assert len(l)==5 and all(re.search(r'overflow\s*0',s)for s in l)
  rate.append([int(re.search(r'updates (\d+)|600 VBlanks (\d+) ticks',s).group(1)or re.search(r'updates (\d+)|600 VBlanks (\d+) ticks',s).group(2))for s in l])
 assert rate[0]==rate[1]==[200,600,300,300,120]
 print(f'PASS {fmt}: 64 previous day foliage/foe images and512 state records exact; cat boundary/gait/jump/retreat records exact; five measured update rates retained, no overflow')
n,m=pixels(a.baseline/'build',a.candidate/'build')
assert n==320 and len(m)==32 and sum(m.values())==75680
assert sum(f.read_bytes()==(a.candidate/'build'/f.name).read_bytes()for f in(a.baseline/'build').glob('*.ppm'))==288
assert all(k.startswith(('cat-','mushroom-','pond-','side-','witch-'))for k in m),m
print('PASS 320 full controller-suite images: 32 inspected cat-tail-local changes, 75680 pixels, 288 byte-identical')
def size(m):
 y,x=np.where(m);return int(x.max()-x.min()+1),int(y.max()-y.min()+1)
for name,want in [('pondjump-00',[(69,89),(46,89)]),('pondjump-25',[(70,88),(48,85)])]:
 dims=[size(mask(img(r/'build/pondjump-exe'/f'{name}.ppm')))for r in(a.marker_old,a.marker_new)]
 assert dims==want
 print('PASS local overhead brush aspect',name,dims, 'ratios',*[round(w/h,3)for w,h in dims])
if a.source44760:
 ar=img(a.source44760);assert ar.shape==(480,640,3)
 r,g,b=ar[329:449,295:365].transpose(2,0,1)
 m=((r>65)&(r>g+32)&(r>b+25))|((r<70)&(g<55)&(b<55))
 dim=size(m);assert dim==(48,117)
 print('PASS C447.60 local source crop',dim,'ratio',round(dim[0]/dim[1],3),'directional only; camera and pose not identical')

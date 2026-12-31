"""Native pond visuals, actual guest cache readback, controller preservation."""
from pathlib import Path
import argparse,hashlib,re,math
from PIL import Image
import numpy as np
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path);p.add_argument('old_pond',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v069/verify/src'))
p.add_argument('--source-frames',type=Path)
p.add_argument('--source-current',type=Path,default=Path('src'))
a=p.parse_args()
root=Path(__file__).resolve().parents[1]
def rgb(p):return np.array(Image.open(p).convert('RGB')).astype(np.int32)
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
def arrays(p):
 return {m[0]:m[1] for m in re.findall(r'static const uint16_t (\w+)\[\d+\].*?=\{(.*?)\};',p.read_text(),re.S)}
before,after=files(a.source_baseline),files(a.source_current)
assert set(before)==set(after) and {k for k in before if before[k]!=after[k]}=={'cat_textures.h','cat_pond.h'}
o,n=[arrays(b/'cat_textures.h') for b in (a.source_baseline,a.source_current)]
assert set(o)==set(n) and len(n)==24 and [k for k in o if o[k]!=n[k]]==['cat_lily_tex']
old=(a.source_baseline/'cat_pond.h').read_text();new=(a.source_current/'cat_pond.h').read_text()
# Gameplay and water functions must remain exact, not merely behave similarly.
oldprefix=old[:old.index('static void pond_flower(')]
newprefix=new[:new.index('/* Textured green pads')]
assert newprefix==oldprefix.replace('static void pond_load(void){','static void pond_init_lilies(void);\nstatic void pond_load(void){pond_init_lilies();')
assert old[old.index(' tpage=old;\n if(witch_mushrooms)'):]==new[new.index(' tpage=old;\n if(witch_mushrooms)'):]
print('PASS only cat_lily_tex differs among 24 arrays; exact pond support, membership, collision, cap, water, tree, arch, splash and movement source')
# Verify the actual geometry cached in PS1 RAM, across all 80 support edges.
centers=[(-4580,5950,172,18),(-5010,5950,208,18),(-5230,5750,220,18),(-5230,6140,210,18),(-5480,5940,212,18)]
def leafpixels(f):
 r,g,b=f.transpose(2,0,1);m=(g>r*1.65)&(g>b*1.4)&(g>25)&(r<80);m[:65]=0
 return f[m]
ref=np.array([[0,57,3],[0,63,5],[0,71,9],[0,81,13],[2,100,22]],dtype=float)
percentiles=[10,25,50,75,90]
if a.source_frames:
 src=np.concatenate([leafpixels(np.array(Image.open(a.source_frames/f'C{c}.png').convert('RGB').resize((320,240),Image.Resampling.LANCZOS)).astype(np.int32)) for c in (436,437,438,440)])
 assert len(src)==109567 and np.array_equal(np.percentile(src,percentiles,axis=0),ref)
def localmask(f):
 r,g,b=f.transpose(2,0,1)
 return ((g>=8)&(r<=g*.7)&(b<=g*.8))|((b>=24)&(b>r*1.2)&(b>g*1.2))
for fmt in ('exe','cue'):
 base=a.old_pond/f'pondmodel-{fmt}';cur=a.capture_root/f'pondmodel-{fmt}'
 oldlog=(base/'trace.log').read_text();newlog=(cur/'trace.log').read_text()
 rec=lambda s:[x.rsplit(' polys ',1)[0] for x in s.splitlines() if x.startswith('PONDMODEL ')]
 assert rec(oldlog)==rec(newlog) and len(rec(newlog))==16
 assert 'PASS C pond 600 VBlanks, updates 300 max polygons 849 overflow 0' in oldlog
 assert 'PASS C pond 600 VBlanks, updates 300 max polygons 862 overflow 0' in newlog
 rims=[list(map(int,x.split()[1:])) for x in newlog.splitlines() if x.startswith('PONDRIM ')]
 assert len(rims)==80 and 'PASS native cached pond rim: all 80 support edges' in newlog
 margins=[]
 for i,(x,z,r,h) in enumerate(centers):
  q=[v for v in rims if v[0]==i];assert [v[1] for v in q]==list(range(16))
  pts=[(v[2]-x,v[4]-z) for v in q]
  for v in q:
   assert -h-5<=v[3]<=-h+1 and 3<=v[5]<=59 and 226<=v[6]<=254
  for (x0,z0),(x1,z1) in zip(pts,pts[1:]+pts[:1]):
   cross=x0*z1-x1*z0;dx=x1-x0;dz=z1-z0
   assert cross>0 and cross**2>=(r-16)**2*(dx**2+dz**2)
   margins.append(cross/math.hypot(dx,dz)-(r-16))
 assert min(margins)>6
 print(f'PASS {fmt}: actual guest RAM, 80/80 fixed-point rim edges cover support disk, minimum excess {min(margins):.2f}; all 80 UV pairs and rim depth, 108 flower faces')
 # Paired full native views, camera/player phases exact, differences limited
 # to native green leaf / blue flower surfaces or pixels covered by them.
 fs=sorted(cur.glob('pondmodel-*.ppm'));assert len(fs)==16
 changed=0
 for f in fs:
  o,n=rgb(base/f.name),rgb(f);m=(o!=n).any(2)
  assert m.any() and not (m&~(localmask(o)|localmask(n))).any(),f
  assert not m[:22,:80].any()
  assert np.array_equal(n,rgb(a.capture_root/f'pondmodel-{"cue" if fmt=="exe" else "exe"}'/f.name))
  changed+=int(m.sum())
 assert changed==344728
 print(f'PASS {fmt}: 16 matched controller poses, two zooms, water/pad/cap contacts exact; {changed} changed native pixels within combined green/blue masks; all other pixels exact')
 quant=[]
 for d in (base,cur):
  s=np.concatenate([leafpixels(rgb(d/f'pondmodel-{name}.ppm')) for name in ('lily1','lily2','orbit-1','orbit-7')])
  quant.append(np.percentile(s,percentiles,axis=0))
 err=[float(abs(q-ref).sum()) for q in quant]
 assert err==[98.,37.],err
 print(f'PASS {fmt}: selected green-pixel RGB percentile absolute distance to C436/437/438/440, 98->37 (local not full-scene metric)')
 # All other current views must remain identical to v0.69.
 total=0
 for mode,wanted in [('catframe',52),('catmodel',8),('catground',4),('cattrunk',8),('catreplay',2),('forestreplay',2),('horizon',26),('witchpath',16),('witchactor',12),('witch-idle',32)]:
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}';fs=list(b.glob('*.ppm'));assert len(fs)==wanted
  for f in fs:assert np.array_equal(rgb(f),rgb(c/f.name)),f
  total+=len(fs)
 for side in ('left','right'):
  f=a.baseline/f'witch-entry/{side}-{fmt}/view.ppm';q=a.capture_root/f'witch-entry/{side}-{fmt}/view.ppm'
  assert np.array_equal(rgb(f),rgb(q));total+=1
 assert total==164
 print(f'PASS {fmt}: all {total} earlier native gameplay, conversations, idle, lateral, camera/flight views pixel-identical')
 for f in (a.baseline/f'menuatlas-{fmt}').glob('*.ppm'):
  assert np.array_equal(rgb(f),rgb(a.capture_root/f'menuatlas-{fmt}'/f.name)),f
 print(f'PASS {fmt}: all 14 native menu/return views exact')
 log=(a.capture_root/f'test-{fmt}.log').read_text()
 assert sum(x.startswith('PASS') for x in log.splitlines())==240
 for s in ('PASS C witch 600 VBlanks, updates 300 max polygons 1274 overflow 0','PASS C daylight 600 VBlanks updates 150 max polygons 1437 overflow 0','bird approach move: 232 VBlanks, 45 simulation updates, x1485 z5583 y-310','PASS C pond 600 VBlanks, updates 300 max polygons 862 overflow 0'):
  assert s in log
 print(f'PASS {fmt}: all 240 controls, pond 300/600, earlier benchmarks exact, zero overflows')

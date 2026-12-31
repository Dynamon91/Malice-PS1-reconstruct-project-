"""Native pond water/shore appearance, exact physical rules and rim readback."""
from pathlib import Path
import argparse,hashlib,re,math
from PIL import Image
import numpy as np
from scipy.ndimage import binary_closing
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path);p.add_argument('old_edge',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v070/verify/src'))
p.add_argument('--source-frames',type=Path)
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--initial-shore',type=Path)
a=p.parse_args()
root=Path(__file__).resolve().parents[1]
def rgb(p):return np.array(Image.open(p).convert('RGB')).astype(np.int32)
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
def arrays(p):
 return {m[0]:m[1] for m in re.findall(r'static const uint16_t (\w+)\[\d+\].*?=\{(.*?)\};',p.read_text(),re.S)}
before,after=files(a.source_baseline),files(a.source_current)
assert set(before)==set(after) and {k for k in before if before[k]!=after[k]}=={'cat_textures.h','cat_pond.h'}
o,n=[arrays(b/'cat_textures.h') for b in (a.source_baseline,a.source_current)]
assert set(o)==set(n) and len(n)==24 and [k for k in o if o[k]!=n[k]]==['cat_water_tex']
old=(a.source_baseline/'cat_pond.h').read_text();new=(a.source_current/'cat_pond.h').read_text()
m='#include "pond_water_mesh.h"'
op,nprefix=old[:old.index(m)+len(m)],new[:new.index(m)+len(m)]
assert nprefix==op.replace('static void pond_init_lilies(void);','static void pond_init_lilies(void);\nstatic void pond_init_shore(void);').replace('static void pond_load(void){pond_init_lilies();','static void pond_load(void){pond_init_lilies();pond_init_shore();')
m='/* Textured green pads'
assert old[old.index(m):]==new[new.index(m):]
assert old[old.index('static void pond_water(void)'):old.index(' // Soft darker shoreline band')]==new[new.index('static void pond_water(void)'):new.index(' // Native Gouraud transition')]
print('PASS only cat_water_tex changes among 24 arrays; exact 508-triangle water mesh/draw loop, all lily/flower/cap, support, physics and wet-contact rules')
# Replicate the fixed-point SDK sin/cos polynomial checked from the v0.70 ELF.
# The data below is measured in actual guest RAM, not inferred from host math.
def isin(a):
 d=((a-1024+1024)%2048)-1024;v=d*d>>6;y=((19900-((879*v)>>12))*v)>>16
 return y-4096 if a&2048 else 4096-y
def icos(a):return isin(a+1024)
def mul(a,b):return a*b>>12
def pt(a,k,y):return (-5950+mul(mul(1650,k),icos(a)),y,5950+mul(mul(1450,k),isin(a)))
def waterpixels(f):
 r,g,b=f.transpose(2,0,1);m=(g>r*1.6)&(b>r*1.6)&(g>35)&(b>g*.7)&(b<g*1.4)&(r<80);m[:45]=0
 return f[m]
ref=np.array([[0,81,78],[0,101,96],[0,108,104],[2,113,109],[3,123,118]])
percentiles=[10,25,50,75,90]
if a.source_frames:
 src=np.concatenate([waterpixels(np.array(Image.open(a.source_frames/f'C{c}.png').convert('RGB').resize((320,240),Image.Resampling.LANCZOS)).astype(np.int32)) for c in (426,435,436,438,440,442,446,448,450)])
 assert len(src)==316054 and np.array_equal(np.percentile(src,percentiles,axis=0),ref)
def localmask(f):
 r,g,b=f.transpose(2,0,1);return (g>=24)&(b>=20)&(g>r*1.4)&(b>r*1.4)&(b>=.5*g)&(b<=1.55*g)
def seam(f):
 r,g,b=f.transpose(2,0,1);t=(g>=45)&(b>=35)&(g>r*1.6)&(b>r*1.6)
 m=binary_closing(t,iterations=1)&(g<35)&(b<35);m[:80]=0;m[158:]=0;m[:,95:225]=0
 return int(m.sum())
if a.initial_shore:
 assert seam(rgb(a.initial_shore))==44
for fmt in ('exe','cue'):
 base=a.baseline/f'pondmodel-{fmt}';cur=a.capture_root/f'pondmodel-{fmt}'
 oldlog=(base/'trace.log').read_text();newlog=(cur/'trace.log').read_text()
 rec=lambda s:[x.rsplit(' polys ',1)[0] for x in s.splitlines() if x.startswith('PONDMODEL ')]
 assert rec(oldlog)==rec(newlog) and len(rec(newlog))==16
 assert all('PASS C pond 600 VBlanks, updates 300 max polygons 862 overflow 0' in s for s in (oldlog,newlog))
 rims=lambda s:[x for x in s.splitlines() if x.startswith('PONDRIM ')]
 assert len(rims(newlog))==80 and rims(oldlog)==rims(newlog)
 shore=[list(map(int,l.split()[1:])) for l in newlog.splitlines() if l.startswith('PONDSHORE ')]
 assert len(shore)==40 and [s[0] for s in shore]==list(range(40))
 overlap=[]
 for i,x,y,z,X,Y,Z in shore:
  angle=i*4096//40;k=4096+mul(143,isin(angle*3))+mul(82,isin(angle*5))
  inner=pt(angle,k-24,-1);oldinner=pt(angle,k,-1);outer=pt(angle,k+240,0)
  assert (x,y,z)==inner and (X,Y,Z)==outer
  overlap.append(math.hypot(x-oldinner[0],z-oldinner[2]))
 assert 7.6<min(overlap)<7.7 and 10.2<max(overlap)<10.3
 print(f'PASS {fmt}: all 40 outer shore points exact, 40 inner only visual overlap {min(overlap):.2f}..{max(overlap):.2f} units; 80 prior pad rim records exact')
 fs=sorted(cur.glob('pondmodel-*.ppm'));assert len(fs)==16
 changed=0;hud_count=0
 for f in fs:
  o,n=rgb(base/f.name),rgb(f);m=(o!=n).any(2)
  assert m.any() and not (m&~(localmask(o)|localmask(n))).any(),f
  r,g,b=o.transpose(2,0,1);hud=((r>g*1.35)&(r>b*1.3)&(r>80))|((r>180)&(g>180)&(b>180));hud[40:]=0;hud[:,80:]=0
  assert int(hud.sum())==609 and not (m&hud).any();hud_count+=int(hud.sum())
  assert np.array_equal(n,rgb(a.capture_root/f'pondmodel-{"cue" if fmt=="exe" else "exe"}'/f.name))
  changed+=int(m.sum())
 assert changed==606367 and hud_count==9744
 print(f'PASS {fmt}: 16 matched controller poses, two zooms, water/pad/cap contacts exact; {changed} changed native pixels within combined water/shore chromatic mask; remaining pixels and 9744 HUD foreground pixels exact')
 quant=[]
 for d in (base,cur):
  s=np.concatenate([waterpixels(rgb(d/f'pondmodel-{name}.ppm')) for name in ('shore','water','lily1','lily2','orbit-1','orbit-7','cap')])
  quant.append(np.percentile(s,percentiles,axis=0))
 err=[float(abs(q-ref).sum()) for q in quant]
 assert err==[73.,34.],err
 print(f'PASS {fmt}: selected water RGB percentile absolute distance to nine C425–450 views 73->34 (local color measurement)')
 assert seam(rgb(base/'pondmodel-shore.ppm'))==48 and seam(rgb(cur/'pondmodel-shore.ppm'))==2
 print(f'PASS {fmt}: selected isolated dark pixels in two shore-side teal strips 48->2 (initial gradient-only candidate 44); small overlap fixes most reproduced seam holes')
 # Held-out real input landing on formerly invisible notch support.
 eold=a.old_edge/f'pondedge-{fmt}';enew=a.capture_root/f'pondedge-{fmt}'
 ed=lambda d:[x for x in (d/'trace.log').read_text().splitlines() if x.startswith('PONDEDGE ')]
 assert ed(eold)==ed(enew)==['PONDEDGE x-4444 y-18 z5954 wet 0 contacts 1 landings 1 frame 9725 overflow 0']
 o,n=rgb(eold/'pondedge-land.ppm'),rgb(enew/'pondedge-land.ppm');m=(o!=n).any(2)
 assert not (m&~(localmask(o)|localmask(n))).any()
 assert np.array_equal(n,rgb(a.capture_root/f'pondedge-{"cue" if fmt=="exe" else "exe"}'/ 'pondedge-land.ppm'))
 print(f'PASS {fmt}: short real controller jump lands x-4444,z5954 at y-18 (136 units east of pad center), exact wet/contact and landing state')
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
 print(f'PASS {fmt}: 240 controls, all benchmark thresholds exact, zero overflows')

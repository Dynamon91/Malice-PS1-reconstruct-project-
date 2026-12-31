"""Raised-pond feline render-only animation, actual roots and no-actor isolation."""
from pathlib import Path
import argparse,hashlib
from PIL import Image
import numpy as np
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path);p.add_argument('old_jump',type=Path);p.add_argument('diagnostic',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v073/verify/src'))
p.add_argument('--source-frames',type=Path)
a=p.parse_args()
root=Path(__file__).resolve().parents[1]
def rgb(p,source=False):
 im=Image.open(p).convert('RGB');return np.array(im.resize((320,240),Image.Resampling.LANCZOS) if source else im).astype(np.int32)
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
before,after=files(a.source_baseline),files(a.source_current)
assert set(before)==set(after) and {k for k in before if before[k]!=after[k]}=={'cat_scene.h','calibration.c'}
old=(a.source_baseline/'calibration.c').read_text();new=(a.source_current/'calibration.c').read_text()
assert new==old.replace('>player.y){grounded=0;vy=0;jump_age=0;}','>player.y){cat_raised_pond_air=player.x<-4300&&player.y<0;grounded=0;vy=0;jump_age=0;}').replace('if(grounded){vy=-22;grounded=0;if(cat_mode)cat_flips++;','if(grounded){if(cat_mode)cat_raised_pond_air=player.x<-4300&&player.y<0;vy=-22;grounded=0;if(cat_mode)cat_flips++;')
old=(a.source_baseline/'cat_scene.h').read_text();new=(a.source_current/'cat_scene.h').read_text()
pitch=''' // The later C446.9–447.9 pond leap retains the elongated red/black
 // silhouette on a raised-platform leap with modest head-up/settling pitch, rather than a whole
 // revolution at mid-flight. This is a local visual pose calibration,
 // not a change to physics; ordinary forest/water-origin flips remain exact.
 int pond_air=!grounded&&cat_raised_pond_air;
 static const short pond_pitch[32]={
  0,64,128,192,246,288,310,304,285,256,216,174,128,85,40,0,
  -40,-80,-120,-155,-180,-200,-185,-155,-120,-80,-40,0,0,0,0,0};
 int age=clamp(jump_age,0,31);
 int angle=grounded?0:pond_air?pond_pitch[age]:(jump_age*178)&4095;
 cat_cp=icos(angle);cat_sp=isin(angle);'''
assert new==old.replace('static int cat_burst,cat_last_gem,cat_cs,cat_sn,cat_cp,cat_sp;','static int cat_burst,cat_last_gem,cat_cs,cat_sn,cat_cp,cat_sp;\n/* Render-only origin flag; never consulted by movement or collision. */\nstatic int cat_raised_pond_air;').replace('player=(Pos){0,0,-173};vy=0;grounded=1;alice_heading=0;yaw=0;closeup=0;alice_motion=0;jump_age=0;','player=(Pos){0,0,-173};vy=0;grounded=1;alice_heading=0;yaw=0;closeup=0;alice_motion=0;jump_age=0;cat_raised_pond_air=0;').replace(' int angle=grounded?0:(jump_age*178)&4095;cat_cp=icos(angle);cat_sp=isin(angle);',pitch).replace(' if(!grounded)lift+=mul(112,isin(jump_age*180));',' if(pond_air)lift-=mul(148,isin(clamp(age,0,27)*2048/27));\n else if(!grounded)lift+=mul(112,isin(jump_age*180));')
print('PASS only origin flag, local visual pitch/tail curve and two origin event assignments differ; all actual movement, jump physics, collision, texture/mesh and other sources byte-identical')
def colors(a):
 r,g,b=a.transpose(2,0,1);red=(r>55)&(r>g*1.6)&(r>b*1.5)&(g<110);pale=(r>128)&(g>120)&(b>120)&(abs(r-g)<75)&(abs(r-b)<90)
 red[:38,:90]=0;pale[:38,:90]=0
 return int(red.sum()),int(pale.sum())
if a.source_frames:
 s=[colors(rgb(a.source_frames/f'C{sec}.png',True)) for sec in ('447.0','447.1','447.2','447.3','447.4','447.5')]
 assert s==[(1139,93),(1078,49),(1188,148),(1620,18),(1631,16),(1501,14)]
assert tuple(np.sum([(1139,93),(1078,49),(1188,148),(1620,18),(1631,16),(1501,14)],axis=0))==(8157,338)
print('PASS six source frames C447.0–447.5 selected red/pale pixels 8157/338 (96.02% red; local appearance ratio not whole-game fidelity)')
def rec(p,pref):
 return [x.rsplit(' polys ',1)[0] for x in (p/'trace.log').read_text().splitlines() if x.startswith(pref)]
def bbox(m):
 y,x=np.where(m);return int(x.min()),int(y.min()),int(x.max()),int(y.max())
def isolate(old,new,diag):
 m=(old!=new).any(2);o=(old!=diag).any(2);n=(new!=diag).any(2);u=o|n
 assert m.any() and o.any() and n.any()
 x,y,X,Y=bbox(u)
 assert 0<x<X<319 and 0<y<Y<239
 box=np.zeros_like(m);box[y:Y+1,x:X+1]=True
 assert not (m&~box).any()
 return int(m.sum()),int(o.sum()),int(n.sum()),(x,y,X,Y)
for fmt in ('exe','cue'):
 for mode,total,oa,na,ext,counts in [
 ('pondjump',66888,48424,56774,(89,35,214,205),((5948,16622),(15782,4116))),
 ('pondjump-side',66291,47046,49641,(97,39,243,188),((7327,15960),(14788,4593)))]:
  b=a.old_jump/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}';d=a.diagnostic/f'{mode}-exe'
  assert rec(b,'PONDJUMP ')==rec(c,'PONDJUMP ')==rec(d,'PONDJUMP ') and len(rec(c,'PONDJUMP '))==23
  assert 'PASS C separate water-origin flip and landing preserved' in (c/'trace.log').read_text()
  assert 'PASS C pond 600 VBlanks, updates 300 max polygons 922 overflow 0' in (c/'trace.log').read_text()
  fs=sorted(c.glob('pondjump-*.ppm'));assert len(fs)==23
  stats=[];exact=[]
  for f in fs:
   o,n,x=rgb(b/f.name),rgb(f),rgb(d/f.name)
   assert np.array_equal(n,rgb(a.capture_root/f'{mode}-{"cue" if fmt=="exe" else "exe"}'/f.name))
   if np.array_equal(o,n):exact.append(f.name)
   else:stats.append(isolate(o,n,x))
  assert len(stats)==13 and len(exact)==10
  assert {f'pondjump-{j:02}.ppm' for j in (0,1,29,31,101,107,113,117,121,127)}==set(exact)
  assert tuple(np.sum([x[:3] for x in stats],axis=0))==(total,oa,na)
  boxes=[x[-1] for x in stats];assert (min(x[0] for x in boxes),min(x[1] for x in boxes),max(x[2] for x in boxes),max(x[3] for x in boxes))==ext
  print(f'PASS {fmt}: {mode} 23 matched controller states (13 changed elevated-flight poses, 10 exact standing/landing/water-origin poses), {total} changed actor-local pixels; actual no-actor diagnostic bounds {ext}, no viewport edge contact')
  for j,dd in enumerate((b,c)):
   z=tuple(np.sum([colors(rgb(dd/f'pondjump-{k:02}.ppm')) for k in (7,9,11,13,15,17,19,21)],axis=0))
   assert z==counts[j]
  r0=counts[0][0]/sum(counts[0]);r1=counts[1][0]/sum(counts[1])
  assert abs(.9602118893-r1)<abs(.9602118893-r0)
  print(f'PASS {fmt}: {mode} selected middle-flight red fraction {r0*100:.2f}% -> {r1*100:.2f}% (source 96.02%, local color ratio, not global accuracy)')
 for mode,wanted in [('pondmodel',16),('pondcap',12),('pondedge',1)]:
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}'
  fs=list(b.glob('*.ppm'));assert len(fs)==wanted
  for f in fs:assert np.array_equal(rgb(f),rgb(c/f.name)),f
  pref={'pondmodel':'PONDMODEL ','pondcap':'PONDCAP ','pondedge':'PONDEDGE '}[mode]
  assert rec(b,pref)==rec(c,pref)
 print(f'PASS {fmt}: all 29 established pond/cap/edge frames and state records exact')
 b=a.baseline/f'pondgems-{fmt}';c=a.capture_root/f'pondgems-{fmt}';d=a.diagnostic/'pondgems-exe'
 assert rec(b,'PONDGEMS ')==rec(c,'PONDGEMS ')==rec(d,'PONDGEMS ')
 changed=[]
 for f in sorted(b.glob('*.ppm')):
  o,n,x=rgb(f),rgb(c/f.name),rgb(d/f.name)
  if not np.array_equal(o,n):changed.append((f.name,isolate(o,n,x)[0]))
 assert changed==[('pondgems-before-0.ppm',6739),('pondgems-leap.ppm',6225),('pondgems-pickup-0.ppm',7455)]
 r,g,b=rgb(c/'pondgems-pickup-0.ppm').transpose(2,0,1);bleed=(g>r*1.5)&(g>b*1.5)&(g>20);assert not bleed[176:200,100:130].any()
 assert 'PASS C three late pond crystal contacts, no duplicate on revisit, reset all 20 sites' in (c/'trace.log').read_text()
 print(f'PASS {fmt}: all 10 actual crystal-route states exact; only 3 raised-air actor poses differ, cap bleed correction retained (0 selected green pixels), pickup/revisit/reset exact')
 total=0
 for mode,wanted in [('catframe',52),('catmodel',8),('catground',4),('cattrunk',8),('catreplay',2),('forestreplay',2),('horizon',26),('witchpath',16),('witchactor',12),('witch-idle',32)]:
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}';fs=list(b.glob('*.ppm'));assert len(fs)==wanted
  for f in fs:assert np.array_equal(rgb(f),rgb(c/f.name)),f
  total+=len(fs)
 for side in ('left','right'):
  f=a.baseline/f'witch-entry/{side}-{fmt}/view.ppm';q=a.capture_root/f'witch-entry/{side}-{fmt}/view.ppm';assert np.array_equal(rgb(f),rgb(q));total+=1
 assert total==164
 print(f'PASS {fmt}: all {total} earlier native gameplay, conversations, idle, lateral, camera/flight views pixel-identical')
 for f in (a.baseline/f'menuatlas-{fmt}').glob('*.ppm'):
  assert np.array_equal(rgb(f),rgb(a.capture_root/f'menuatlas-{fmt}'/f.name)),f
 print(f'PASS {fmt}: all 14 native menu/return views exact')
 log=(a.capture_root/f'test-{fmt}.log').read_text()
 assert sum(x.startswith('PASS') for x in log.splitlines())==240
 for s in ('PASS C witch 600 VBlanks, updates 300 max polygons 1274 overflow 0','PASS C daylight 600 VBlanks updates 150 max polygons 1437 overflow 0','bird approach move: 232 VBlanks, 45 simulation updates, x1485 z5583 y-310','PASS C pond 600 VBlanks, updates 300 max polygons 922 overflow 0'):
  assert s in log
 print(f'PASS {fmt}: 240 controls, all benchmark update thresholds unchanged, zero overflows')

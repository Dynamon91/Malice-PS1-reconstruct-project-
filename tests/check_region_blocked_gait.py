"""Fresh native proof of blocked gait and directional jump in four regions."""
from pathlib import Path
import argparse,hashlib
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for n in ('baseline','candidate','probe','witchprobe'):p.add_argument(n,type=Path)
a=p.parse_args()
def sources(r):return {f.name:hashlib.sha256(f.read_bytes()).digest()for f in(r/'src').iterdir()if f.is_file()}
b,c=map(sources,(a.baseline,a.candidate));names={n+'_scene.h'for n in('day','fire','escort','moon')}
assert b.keys()==c.keys() and {n for n in b if b[n]!=c[n]}==names
for name in ('day','fire','escort','moon'):
 x=(a.baseline/'src'/f'{name}_scene.h').read_text();y=(a.candidate/'src'/f'{name}_scene.h').read_text()
 jump='||(pressed&PAD_CROSS)' if name in('day','moon')else ''
 new=''' // Motion follows accepted displacement while grounded, but intended
 // facing and directional airborne poses are retained.
 int moved=player.x!=oldx||player.z!=oldz;
 alice_motion=!!(dx||dz)&&(!grounded||moved'''+jump+''');
 if(dx||dz){if(alice_motion)steps++;'''
 assert y.count(new)==1
 assert y.replace(' int oldx=player.x,oldz=player.z;\n','').replace(new,' alice_motion=!!(dx||dz);if(alice_motion){steps++;')==x
assert (a.baseline/'tests/psx_harness.c').read_bytes()==(a.candidate/'tests/psx_harness.c').read_bytes()
print('PASS only the four grounded locomotion flags and step increments change; existing collision, position, facing, jump, rendering and harness source exact')
def img(f):return np.array(Image.open(f).convert('RGB'))
def lines(d,tag):return [l for l in(d/'trace.log').read_text().splitlines()if l.startswith(tag)]
def pixels(x,y):
 names={f.name for f in x.glob('*.ppm')};assert names=={f.name for f in y.glob('*.ppm')}
 return len(names),{n:k for n in sorted(names)if(k:=int(np.any(img(x/n)!=img(y/n),axis=2).sum()))}
def exact(x,y,count):
 n={f.name for f in x.glob('*.ppm')};assert len(n)==count and n=={f.name for f in y.glob('*.ppm')}
 assert all((x/f).read_bytes()==(y/f).read_bytes()for f in n)
cases={5:(-495,259,-495,127,0,2048,-132,21,28,-495,0,259),
       9:(330,0,210,0,1024,3072,-121,21,28,330,0,0),
       13:(0,810,0,690,0,2048,-121,19,5,0,-50,1040),
       15:(190,0,70,0,1024,3072,-100,19,28,190,0,0)}
held={5:[3025,2970,2636],9:[2850,3065,3090],13:[2459,2733,2876],15:[9083,9638,9721]}
jumpdiff={5:{'regionjump-27.ppm':3019},9:{'regionjump-23.ppm':1136,'regionjump-27.ppm':2621},13:{'regionjump-23.ppm':2135,'regionjump-27.ppm':1138},15:{'regionjump-23.ppm':9532,'regionjump-27.ppm':9268}}
for fmt in('exe','cue'):
 full=[[l for l in(r/'build'/f'test-{fmt}.log').read_text().splitlines()if l.startswith('PASS')]for r in(a.baseline,a.candidate)]
 assert len(full[0])==len(full[1])==240 and full[0]==full[1]
 for area,(x,z,rx,rz,heading,rh,apex,air,hits,jx,jy,jz)in cases.items():
  g=[a.probe/'build'/f'regiongait-{v}-{area}-{fmt}'for v in('before','after')]
  j=[a.probe/'build'/f'regionjump-{v}-{area}-{fmt}'for v in('before','after')]
  for i,q in enumerate(g):
   assert lines(q,'REGIONGAIT ')==[f'REGIONGAIT {area} touch x {x} y 0 z {z} yaw 0',f'REGIONGAIT {area} held x {x} y 0 z {z} collisions 35 moving {0 if i else 35} idle {35 if i else 0} steps {0 if i else 35} heading {heading} released 0',f'REGIONGAIT {area} retreat x {rx} y 0 z {rz} steps 12 collisions 0 heading {rh} idle 1']
   assert lines(q,'PASS REGIONGAIT ')==[f'PASS REGIONGAIT {area} actual blocked locomotion and retreat']
   if fmt=='cue':exact(q,a.probe/'build'/f'regiongait-{"after" if i else "before"}-{area}-exe',5)
  assert pixels(*g)==(5,{f'regiongait-hold-{k:02d}.ppm':v for k,v in zip((10,22,34),held[area])})
  for i,q in enumerate(j):
   assert lines(q,'REGIONJUMPEND ')==[f'REGIONJUMPEND {area} root {jx} {jy} {jz} apex {apex} airborne {air} collisions {hits}']
   assert lines(q,'PASS REGIONJUMP ')==[f'PASS REGIONJUMP {area} actual directional jump']
   if fmt=='cue':exact(q,a.probe/'build'/f'regionjump-{"after" if i else "before"}-{area}-exe',6)
  v,w=[lines(q,'REGIONJUMP ')for q in j];assert len(v)==len(w)==28 and v==w
  assert pixels(*j)==(6,jumpdiff[area])
  print(f'PASS {fmt} area 6/1/{area}: stationary35 collisions retained; gait/steps35→0; orientation and12 retreat steps exact;28 jump state records, apex{apex}, airborne{air} and post-jump position exact')
 for mode,tag,num,nrec in [('catmodel','CATMODEL ',8,8),('catframe','CATFRAME ',52,52),('pondjump','PONDJUMP ',23,23),('pondjump-side','PONDJUMP ',23,23),('dayfoeloop','DAYFOELOOP ',32,256),('daylateleaves','DAYLATELEAVES ',32,256),('witchpath','WPATH ',16,7),('sandblock-after-trunk','SANDBLOCK ',5,3),('sandblock-after-rock','SANDBLOCK ',5,3),('catgait-after','CATGAIT ',6,3)]:
  x,y=[r/'build'/f'{mode}-{fmt}'for r in(a.baseline,a.candidate)]
  exact(x,y,num);u,v=lines(x,tag),lines(y,tag);assert len(u)==len(v)==nrec and u==v
  if mode=='witchpath':assert lines(x,'WITCHCAM ')==lines(y,'WITCHCAM ') and len(lines(x,'WITCHCAM '))==10
 x=a.witchprobe/'build'/f'witchside-after-{fmt}';y=a.candidate/'build'/f'witchside-after-{fmt}'
 exact(x,y,4);assert lines(x,'WITCHSIDE ')==lines(y,'WITCHSIDE ')
 print(f'PASS {fmt}: all240 full PASS lines exact;206 earlier model/witch/day/collision views and tagged native states exact; no change to five measured update rates')
n,m=pixels(a.baseline/'build',a.candidate/'build')
want={'day-bird-standing.ppm':540,'day-cliff-approach.ppm':1532,'day-cliff-key.ppm':1781,'day-exit-approach.ppm':2995,'day-exit-limit.ppm':4952,'day-foe-approach.ppm':2137,'day-key-launch.ppm':2079,'day-shore.ppm':1737,'escort-final-stem.ppm':380,'escort-gold2.ppm':1140,'escort-green-gold.ppm':375,'escort-green-stem.ppm':413,'escort-lower-edge.ppm':1220,'escort-pink.ppm':1411,'escort-second-approach.ppm':1449,'fire-final-ring-return.ppm':1616,'fire-late-leaf.ppm':773,'fire-late-move-zero.ppm':1417,'fire-late-puff.ppm':1061,'fire-late-zero.ppm':1412,'fire-shelf-edge.ppm':3074,'moon-bend.ppm':6976,'moon-gold-flash.ppm':624,'moon-turn.ppm':5044}
assert n==320 and m==want and sum(m.values())==46138
assert sum(f.read_bytes()==(a.candidate/'build'/f.name).read_bytes()for f in(a.baseline/'build').glob('*.ppm'))==296
print('PASS 320 full controller-suite images: 24 inspected actor-local gait/phase changes,46138 pixels,296 byte-identical; targeted 20 held/retreat views 12 changed54146, 24 jump views7 post-landing changes28849')

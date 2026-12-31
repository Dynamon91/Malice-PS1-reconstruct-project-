"""Current native phase after conversation composition changed route timing.
Earlier phase-sensitive exact assertions remain separately run on archived
v0.63 and v0.66 evidence; this checks current images and source preservation.
"""
import hashlib,json,re
from pathlib import Path
import numpy as np
from check_day_fern_frames import rgb,sha,scene,sprout,redmask
root=Path(__file__).resolve().parents[1]
v=json.loads((root/'tests/day_fern_baseline.json').read_text())
for name,digest in {
 'day_scene.h':'d779a5178083a1ebafd763a781995e02361487251de761fcb02bff7793e1748f',
 'day_birds.h':'b7f7d4c42b423f8d82de33a29fe9d82af93205e3847fb0b89dbd251654c76721',
 'day_alice_model.h':'79789ca0b3c3609a37d883d5d60e7c9bbcdfa5ebbe95539615a0ac57d8774bac',
}.items():
 assert hashlib.sha256((root/'src'/name).read_bytes()).hexdigest()==digest
 print('PASS unchanged source',name)
for fmt in ('exe','cue'):
 base=root/f'build/horizon-{fmt}'
 old=root/f'evidence/v066-day-live-baseline/horizon-{fmt}'
 log=(root/f'build/test-horizon-{fmt}.log').read_text()
 for s in (
  'FERNS landing mask=f polys=126 far=0 camera=1560,-730,1320',
  'FERNS orbit union=1f max=142 far=0',
  'HAZE orbit 79 shore views, 49 open views, max 3 forms, max polygons 505',
  'HAZE transition 47 updates maximum step 127 of 4096, max polygons 1214',
  'PASS C daylight 600 VBlanks updates 150 max polygons 1437 overflow 0',
  'ISLAND side=ca37217e support=ffffffff',
  'FLY 74 distinct update samples, eight phase bins, tip -293..236 span 4..570 max polygons 52, exact grip',
 ):assert s in log,s
 a=rgb(old/'day-island-land.ppm');b=rgb(base/'day-island-land.ppm')
 d=(a!=b).any(2);y,x=np.where(d)
 assert d.sum()==1447 and (x.min(),y.min(),x.max(),y.max())==(122,71,228,125)
 assert scene(b,'new')==dict(cap_width=142,cap_height=103,actor_height=85,warm=18)
 assert sha(b[143:180,103:143])==v['fern']['final_crop_sha'] and sprout(b)==v['fern']['new']
 print(f'PASS {fmt}: fern crop exact; 75,353 landing pixels exact, different bounded idle pose')
 for name,h in v['shore'].items():assert sha(rgb(base/name)[180:])==h
 print(f'PASS {fmt}: all 96,000 original lower coastal pixels exact')
 poses=re.findall(r'FLY pose (\d+) phase=(\d+) tip=(-?\d+) span=(\d+) polys=(\d+) grip=(\d+) wings=(\d+) hash=([0-9a-f]+)',log)
 assert len(poses)==8 and sorted(int(t[0]) for t in poses)==list(range(8))
 hashes=[];counts={}
 for bn,ph,tip,sp,poly,grip,wng,h in poses:
  assert int(ph)//512==int(bn) and int(poly)<=52 and grip=='0' and wng=='3' and h=='b85f9dfc'
  img=rgb(base/f'day-fly-pose-{bn}.ppm');m=redmask(img);hashes.append(sha(m.astype(np.uint8)));counts[int(bn)]=int(m.sum())
  assert len(np.unique(img[m],axis=0))>=120
 assert len(set(hashes))==8 and list(counts[j] for j in range(8))==[889,547,570,568,508,688,984,1004]
 print(f'PASS {fmt}: 74 actual flight samples/eight distinct visible masks (508..1004 pixels), original material and exact grip, same supports and haze')
 log=(root/f'build/test-{fmt}.log').read_text()
 assert 'bird approach move: 232 VBlanks, 45 simulation updates, x1485 z5583 y-310' in log
 assert 'bird approach x1496 z5583 y-310 seen1 keys3 lower0 falls0' in log
 assert 'PASS C tall nest forms approached with three carried ground-route keys' in log
 assert len(re.findall(r'^PASS',log,re.M))==240
 print(f'PASS {fmt}: genuine bird approach x1485 after 45 simulation updates/232 VBlanks; retains 3 keys and no fall, all 240 controls')
frames=list((root/'build/horizon-exe').glob('*.ppm'));assert len(frames)==26
for p in frames:assert sha(rgb(p))==sha(rgb(root/'build/horizon-cue'/p.name)),p.name
print('PASS all 26 current horizon/flight captures identical EXE/CUE')

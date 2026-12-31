"""Coherent integration of independently verified environment studies and current model."""
from pathlib import Path
import argparse,hashlib,re
p=argparse.ArgumentParser()
p.add_argument('model_baseline',type=Path)
p.add_argument('environment_baseline',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-model',type=Path,default=Path('release/model-priority/actor-gait-v2/src'))
p.add_argument('--source-environment',type=Path,default=Path('release/v110/moon-cloud-prep/balanced/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--harness-model',type=Path,default=Path('release/model-priority/actor-gait-v2/tests/psx_harness.c'))
p.add_argument('--harness-environment',type=Path,default=Path('release/v110/moon-cloud-prep/balanced/tests/psx_harness.c'))
p.add_argument('--harness-current',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--exact-baseline',type=Path,default=Path('release/model-priority/bat-boot-v2/build'))
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
e,m,n=files(a.source_environment),files(a.source_model),files(a.source_current)
assert set(e)==set(n)
model={'alice_model.h','day_alice_model.h','day_alice_clothing_texture.h','day_alice_textures.h'}
wrapper={'escort_scene.h','moon_scene.h','fire_scene.h'}
for k in e:
 if k in model:assert n[k]==m[k],k
 elif k not in wrapper:assert n[k]==e[k],k
for name,marker,start,end in [
 ('escort_scene.h','escort_npc_draw();alice_draw();day_health_hud();escort_dialog_draw();','escort_npc_draw();\n // Cool reflected','day_health_hud();escort_dialog_draw();'),
 ('moon_scene.h','alice_draw();day_health_hud();','// Source C1504--1548','day_health_hud();'),
 ('fire_scene.h','alice_draw();day_health_hud();','// Warm/carmine local cast','day_health_hud();')]:
 s=(a.source_environment/name).read_text();x=(a.source_model/name).read_text();y=(a.source_current/name).read_text();b=x.index(start);c=x.index(end,b)+len(end)
 assert s.count(marker)==1 and y==s.replace(marker,x[b:c]),name
e=a.harness_environment.read_text();m=a.harness_model.read_text();n=a.harness_current.read_text()
a0=m.index(' if(argc>4&&!strcmp(argv[4],"humanphase")){');b=m.index(' #define POSE(h,b)',a0);i=e.index(' #define POSE(h,b)')
assert n==e[:i]+m[a0:b]+e[i:]
print('PASS exact final isolated environment source and latest shared model/texture source combined; existing actor-light wrappers and optional test modes preserved; gameplay harness unchanged')
def lines(d,tag):return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith(tag)]
def states(l):return [x.rsplit(' polys ',1)[0] for x in l]
def exact_frames(b,c,pattern='*.ppm'):
 fs=sorted(b.glob(pattern));assert fs
 assert {f.name for f in fs}=={f.name for f in c.glob(pattern)}
 for f in fs:assert (c/f.name).read_bytes()==f.read_bytes(),f
 return len(fs)
for fmt in ('exe','cue'):
 assert sum(l.startswith('PASS') for l in (a.capture_root/f'test-{fmt}.log').read_text().splitlines())==240
 b=a.exact_baseline/f'humanexact-{fmt}';c=a.capture_root/f'humanexact-{fmt}'
 assert exact_frames(b,c)==8 and states(lines(b,'HUMANEXACT '))==states(lines(c,'HUMANEXACT '))
 b=a.model_baseline/f'humanwalk-{fmt}';c=a.capture_root/f'humanwalk-{fmt}'
 assert exact_frames(b,c)==31 and states(lines(b,'HUMANWALK '))==states(lines(c,'HUMANWALK '))
 print(f'PASS {fmt}: all8 exact idle angle and31 current moving Alice captures byte-identical, states identical')
 for m,tag,num in [('escortpacket','PACKET ',2816),('escortfirstpacket','PACKET ',256),('sandplant','SANDPACKET ',256),('sandrock','SANDROCKPACKET ',256),('sandlight','SANDLIGHTPACKET ',256),('firecorridor','FIREPACKET ',512),('fireleaf','FIRELEAFPACKET ',256),('fireoverhead','FIREOVERHEADPACKET ',256)]:
  b=a.environment_baseline/f'{m}-{fmt}';c=a.capture_root/f'{m}-{fmt}'
  old=lines(b,tag);new=lines(c,tag)
  assert len(old)==len(new)==num,(m,len(old),len(new))
  for x,y in zip(old,new):
   assert x.split(' bytes ')[0]==y.split(' bytes ')[0] and int(y.split(' drop ')[-1].split()[0])==0,(m,x,y)
  assert re.findall(r'600 VBlanks updates (\d+)',(b/'trace.log').read_text())==re.findall(r'600 VBlanks updates (\d+)',(c/'trace.log').read_text()),m
  print(f'PASS {fmt} {m}: {num} matched logic/stress records, zero rejected GPU submissions, benchmark update counts retained')
 for m,tag in [('sandrocklate','SANDROCKLATE '),('fireboundary','FIREBOUNDARY ')]:
  b=a.environment_baseline/f'{m}-{fmt}';c=a.capture_root/f'{m}-{fmt}'
  assert states(lines(b,tag))==states(lines(c,tag)),m
  assert re.findall(r'600 VBlanks updates (\d+)',(b/'trace.log').read_text())==re.findall(r'600 VBlanks updates (\d+)',(c/'trace.log').read_text()),m
 b=a.environment_baseline/f'moonload-{fmt}';c=a.capture_root/f'moonload-{fmt}'
 assert lines(b,'MOONLOAD ')==lines(c,'MOONLOAD ') and lines(b,'MOONPHASE ')==lines(c,'MOONPHASE ')
 # Initial phase and celestial/black frames are actor-free (corridor
 # is deliberately changed by current actor light/geometry).
 for x in b.glob('*.ppm'):
  if x.name!='moonload-corridor.ppm':assert x.read_bytes()==(c/x.name).read_bytes(),x
 print(f'PASS {fmt}: special late side routes and all celestial phase/transition state exact, actor-free eclipse frames identical')
paths=sorted(x for x in a.capture_root.glob('*.ppm') if (a.model_baseline/x.name).is_file());assert len(paths)>=320
diff=[x.name for x in paths if x.read_bytes()!=(a.model_baseline/x.name).read_bytes()]
assert diff and all(v.startswith(('sand-','fire-','moon-')) for v in diff),diff
print(f'PASS {len(paths)-len(diff)} matching unrelated full-suite frames identical; {len(diff)} intentional integrated Area7/9/15 environment views changed; no regression to current model, cat, wing, day or escort')

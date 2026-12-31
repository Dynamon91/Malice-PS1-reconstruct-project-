"""Model-priority pass, actual equal phase geometry and preserved native controls."""
from pathlib import Path
import argparse,hashlib,re,subprocess,tempfile,shutil
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','phase_baseline','old_off','new_off'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v098/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,default=Path('release/v098/sandrock-prep/culled/tests/psx_harness.c'))
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--generators',type=Path,default=Path('tools'))
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(old)==set(new) and {k for k in old if old[k]!=new[k]}=={'day_alice_model.h','day_alice_textures.h'}
s=(a.source_baseline/'day_alice_model.h').read_text();n=(a.source_current/'day_alice_model.h').read_text()
# Every change must be inside the model: head, tail or trouser/cuff envelope.
def cut(x):
 b=x.index('static void day_a_head(');e=x.index('static Pos day_bat_point(',b)
 return (x[:b]+x[e:]).replace('day_a_cloth_limb(knee,ankle,9,10);','day_a_cloth_limb(knee,ankle,9,15);').replace('(Pos){ankle.x,ankle.y-13,ankle.z},(Pos){ankle.x,ankle.y-6,ankle.z},10,12,0xf0e9ce','(Pos){ankle.x,ankle.y-8,ankle.z},(Pos){ankle.x,ankle.y-5,ankle.z},10,12,0xf0e9ce')
assert cut(s)==cut(n)
s=(a.source_baseline/'day_alice_textures.h').read_text();n=(a.source_current/'day_alice_textures.h').read_text()
split='static const uint16_t day_bat_wood'
assert s[s.index(split):]==n[n.index(split):]
h=a.old_harness.read_text();q=a.new_harness.read_text();start=' if(argc>4&&!strcmp(argv[4],"humanphase")){';end=' #define POSE(h,b)'
assert q.count(start)==1 and q[:q.index(start)]==h[:h.index(end)] and q[q.index(end):]==h[h.index(end):]
print('PASS only shared C head/locks, independent open/blink face art, trouser flare/cuff and optional equal-phase harness change. Bat textures/geometry, joints, root, collision and all other source exact.')
with tempfile.TemporaryDirectory() as d:
 d=Path(d);(d/'src').mkdir();(d/'build').mkdir()
 shutil.copy(a.generators/'make_day_alice_textures.py',d)
 subprocess.run(['python',str(d/'make_day_alice_textures.py')],cwd=d,check=True)
 assert (d/'src/day_alice_textures.h').read_bytes()==(a.source_current/'day_alice_textures.h').read_bytes()
print('PASS independent regenerated face/blink exact, all Bat words preserved')
def img(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def lines(d,tag):return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith(tag)]
def states(l):return [x.rsplit(' polys ',1)[0] for x in l]
def redspan(x,support):
 r,g,b=x.transpose(2,0,1);m=support&(r>90)&(r>g*2.15)&(g>b+7)&(r-b>65)
 y,u=np.where(m);assert len(u)>200
 return (int(u.max()-u.min()+1),int(y.max()-y.min()+1),int(len(u)))
for fmt in ('exe','cue'):
 b=a.phase_baseline/f'humanphase-{fmt}';c=a.capture_root/f'humanphase-{fmt}';o=a.old_off/f'humanphase-{fmt}';n=a.new_off/f'humanphase-{fmt}'
 assert states(lines(b,'HUMANPHASE '))==states(lines(c,'HUMANPHASE ')) and len(lines(c,'HUMANPHASE '))==8
 changed=0
 for i in range(8):
  f=f'humanphase-{i}.ppm';x,y,u,v=[img(d/f) for d in (b,c,o,n)]
  assert np.array_equal(u,v),f
  m=np.any(x!=y,axis=2);so=np.any(x!=u,axis=2);sn=np.any(y!=v,axis=2);support=so|sn
  assert m.any() and not np.any(m&~support),f
  assert np.array_equal(x[:44,:85],y[:44,:85]),f
  oldred,newred=redspan(x,so),redspan(y,sn)
  if i in (0,4):assert newred[0]>oldred[0]
  print(f'PASS {fmt} angle {i}: native red-lock span {oldred} -> {newred}, {int(m.sum())} pixels only model support; equal idle pose')
  changed+=int(m.sum())
 print(f'PASS {fmt}: all 8 equal-phase views, {changed} model-only changes, off backgrounds and HUD identical')
 assert sum(l.startswith('PASS') for l in (a.capture_root/f'test-{fmt}.log').read_text().splitlines())==240
 # Previous actual stress run: mesh shape can change polygon/packet size,
 # but no GPU rejection, identical frame/root/pad counters and benchmark pace.
 for m,tag,num in [('escortpacket','PACKET ',2816),('escortfirstpacket','PACKET ',256),('sandplant','SANDPACKET ',256),('sandrock','SANDROCKPACKET ',256),('sandlight','SANDLIGHTPACKET ',256),('firecorridor','FIREPACKET ',512),('fireleaf','FIRELEAFPACKET ',256),('fireoverhead','FIREOVERHEADPACKET ',256)]:
  b=a.baseline/f'{m}-{fmt}';c=a.capture_root/f'{m}-{fmt}'
  if not b.exists():continue
  old=lines(b,tag);new=lines(c,tag)
  assert len(old)==len(new)==num
  for x,y in zip(old,new):
   # PACKET order more fields in escort, all before 'bytes' preserved.
   assert x.split(' bytes ')[0]==y.split(' bytes ')[0] and int(y.split(' drop ')[-1].split()[0])==0,(m,x,y)
  btext=(b/'trace.log').read_text();ctext=(c/'trace.log').read_text()
  assert re.findall(r'600 VBlanks updates (\d+)',btext)==re.findall(r'600 VBlanks updates (\d+)',ctext)
  print(f'PASS {fmt} {m}: {num} matched logic/stress records, zero rejected GPU submissions, benchmark update counts retained')
paths=sorted(x for x in a.capture_root.glob('*.ppm') if (a.baseline/x.name).is_file());assert len(paths)>100
diff=[x.name for x in paths if x.read_bytes()!=(a.baseline/x.name).read_bytes()]
assert diff and all(v.startswith(('day-','sand-','fire-','escort-','moon-','wing-')) for v in diff),diff
print(f'PASS {len(paths)-len(diff)} matching unrelated full-suite frames identical; {len(diff)} intentional shared-human area views changed, including wing rider head')

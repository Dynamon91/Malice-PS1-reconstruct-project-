"""Model-priority Bat/boot study with independent off-diagnostics."""
from pathlib import Path
import argparse,hashlib,re,subprocess,tempfile,shutil
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','old_off','new_off'):p.add_argument(v,type=Path)
p.add_argument('--phase-baseline',type=Path,default=Path('release/model-priority/batboot-exact-baseline/build'))
p.add_argument('--old-harness',type=Path,default=Path('release/model-priority/v099-backport/tests/psx_harness.c'))
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v099/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--generators',type=Path,default=Path('tools'))
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(old)==set(new) and {k for k in old if old[k]!=new[k]}=={'day_alice_model.h','day_alice_clothing_texture.h'}
s=(a.source_baseline/'day_alice_model.h').read_text();n=(a.source_current/'day_alice_model.h').read_text()
def outside(x):
 for start,end in [('static void day_bat_shaft(','// Cloth and boot materials'),('static void day_a_shoe(','static void day_a_body(')]:
  if start not in x and start=='static void day_bat_shaft(':start='static void day_a_bat('
  b=x.index(start);e=x.index(end,b);x=x[:b]+x[e:]
 return x.replace('day_a_shoe(ankle,side);','day_a_shoe(ankle);')
assert outside(s)==outside(n)
def words(f):return np.array([int(w,16) for w in re.findall(r'0x[0-9a-f]{4}',f.read_text())],dtype=np.uint16).reshape(64,64)
x=words(a.source_baseline/'day_alice_clothing_texture.h');y=words(a.source_current/'day_alice_clothing_texture.h')
mask=np.zeros((64,64),bool);mask[32:,48:]=True
assert np.array_equal(x[~mask],y[~mask]) and np.any(x[mask]!=y[mask])
h=a.old_harness.read_text();q=a.new_harness.read_text();start=' if(argc>4&&!strcmp(argv[4],"humanphaseexact")){';end=' #define POSE(h,b)'
assert q.count(start)==1 and q[:q.index(start)]==h[:h.index(end)] and q[q.index(end):]==h[h.index(end):]
print('PASS only Bat and shoe mesh, their isolated render calls, and previously unused 16x32 shaft panel change; all other source, original body/face, grip, joint and collision logic and used material words exact')
with tempfile.TemporaryDirectory() as d:
 d=Path(d);(d/'src').mkdir();(d/'build').mkdir()
 shutil.copy(a.generators/'make_day_clothing_texture.py',d)
 subprocess.run(['python',str(d/'make_day_clothing_texture.py')],cwd=d,check=True)
 assert (d/'src/day_alice_clothing_texture.h').read_bytes()==(a.source_current/'day_alice_clothing_texture.h').read_bytes()
print('PASS independently generated atlas exact')
def img(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def lines(d,tag):return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith(tag)]
def states(l):return [x.rsplit(' polys ',1)[0] for x in l]
def cyan(x,support):
 r,g,b=x.transpose(2,0,1);m=support&(g>100)&(b>135)&(g>r*1.6)&(b>r*1.6)
 m[:125,:]=False
 return int(m.sum())
for fmt in ('exe','cue'):
 b=a.phase_baseline/f'humanexact-{fmt}';c=a.capture_root/f'humanexact-{fmt}';o=a.old_off/f'humanexact-{fmt}';n=a.new_off/f'humanexact-{fmt}'
 assert states(lines(b,'HUMANEXACT '))==states(lines(c,'HUMANEXACT ')) and len(lines(c,'HUMANEXACT '))==8
 changed=0;c0=0;c1=0
 for i in range(8):
  f=f'humanexact-{i}.ppm';x,y,u,v=[img(d/f) for d in (b,c,o,n)]
  assert np.array_equal(u,v),f
  m=np.any(x!=y,axis=2);so=np.any(x!=u,axis=2);sn=np.any(y!=v,axis=2);support=so|sn
  assert m.any() and not np.any(m&~support),f
  assert np.array_equal(x[:44,:85],y[:44,:85]),f
  ca,cb=cyan(x,so),cyan(y,sn);c0+=ca;c1+=cb
  changed+=int(m.sum());print(f'PASS {fmt} angle {i}: {int(m.sum())} pixels only Bat/boot support, cyan lower boot pixels {ca} -> {cb}')
 assert c1>c0
 print(f'PASS {fmt}: all 8 equal-absolute-frame views, {changed} accessory/boot changes, off backgrounds/other model and HUD identical, total cyan accent pixels {c0} -> {c1}')
 assert sum(l.startswith('PASS') for l in (a.capture_root/f'test-{fmt}.log').read_text().splitlines())==240
 for m,tag,num in [('escortpacket','PACKET ',2816),('escortfirstpacket','PACKET ',256),('sandplant','SANDPACKET ',256),('sandrock','SANDROCKPACKET ',256)]:
  b=a.baseline/f'{m}-{fmt}';c=a.capture_root/f'{m}-{fmt}'
  old=lines(b,tag);new=lines(c,tag)
  assert len(old)==len(new)==num
  for x,y in zip(old,new):
   assert x.split(' bytes ')[0]==y.split(' bytes ')[0] and int(y.split(' drop ')[-1].split()[0])==0,(m,x,y)
  btext=(b/'trace.log').read_text();ctext=(c/'trace.log').read_text()
  assert re.findall(r'600 VBlanks updates (\d+)',btext)==re.findall(r'600 VBlanks updates (\d+)',ctext)
  print(f'PASS {fmt} {m}: {num} matched logic/stress records, zero rejected GPU submissions, benchmark update counts retained')
 # Additional actual late rock benchmark preserves pace and state (polys may change).
 b=a.baseline/f'sandrocklate-{fmt}';c=a.capture_root/f'sandrocklate-{fmt}'
 assert states(lines(b,'SANDROCKLATE '))==states(lines(c,'SANDROCKLATE '))
 assert re.findall(r'600 VBlanks updates (\d+)',(b/'trace.log').read_text())==re.findall(r'600 VBlanks updates (\d+)',(c/'trace.log').read_text())
paths=sorted(x for x in a.capture_root.glob('*.ppm') if (a.baseline/x.name).is_file());assert len(paths)>100
diff=[x.name for x in paths if x.read_bytes()!=(a.baseline/x.name).read_bytes()]
assert diff and all(v.startswith(('day-','sand-','fire-','escort-','moon-')) for v in diff),diff
print(f'PASS {len(paths)-len(diff)} matching unrelated full-suite frames identical; {len(diff)} intentional armed/unarmed model views changed; wing rider unchanged')

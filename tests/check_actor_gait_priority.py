"""Model-priority animation: same actual root, button sequence and world-frame captures."""
from pathlib import Path
import argparse,hashlib,re
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','route_baseline','old_off','new_off'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v101/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,default=Path('release/model-priority/bat-boot-v2/tests/psx_harness.c'))
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
o,n=files(a.source_baseline),files(a.source_current)
assert set(o)==set(n) and {k for k in o if o[k]!=n[k]}=={'day_alice_model.h'}
s=(a.source_baseline/'day_alice_model.h').read_text();t=(a.source_current/'day_alice_model.h').read_text()
# Matrices/pages/Bat materials never change; only geometry offsets inside
# the affected render functions. Shared wing head keeps neutral wrapper.
p0=s.index('static void day_a_head(');p1=t.index('static void day_a_head_pose(')
assert s[:p0]==t[:p1]
start='static Pos day_bat_point(';end='static void day_a_overalls('
assert s[s.index(start):s.index(end)]==t[t.index(start):t.index(end)]
start='static void day_a_shoe(';end='static void day_a_body('
assert s[s.index(start):s.index(end)]==t[t.index(start):t.index(end)]
assert 'static void day_a_head(int bob){day_a_head_pose(bob,0);}' in t
assert 'grounded&&alice_motion&&day_riding!=1' in t and 'int lean=active_walk?12:(!grounded&&day_riding!=1?8:0);' in t
h=a.old_harness.read_text();q=a.new_harness.read_text();start=' if(argc>4&&!strcmp(argv[4],"humanwalk")){';end=' #define POSE(h,b)'
assert q.count(start)==1 and q[:q.index(start)]==h[:h.index(end)] and q[q.index(end):]==h[h.index(end):]
print('PASS only shared human visual joint/mesh offsets and optional actual controller route change; all gameplay/ground/weapon geometry, textures, other scene code, neutral wing head exact')
def img(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def lines(d,tag):return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith(tag)]
def states(l):return [x.rsplit(' polys ',1)[0] for x in l]
def foot_span(im,s):
 yy,xx=np.where(s);root=int(yy.max());r,g,b=im.transpose(2,0,1)
 sel=s&(b>110)&(g>65)&(g>r*1.5)&(b>r*1.5);sel[:root-25]=False
 row,col=np.where(sel);assert len(col)>40
 return int(col.max()-col.min()+1)
for fmt in ('exe','cue'):
 b=a.route_baseline/f'humanwalk-{fmt}';c=a.capture_root/f'humanwalk-{fmt}';o=a.old_off/f'humanwalk-{fmt}';n=a.new_off/f'humanwalk-{fmt}'
 assert states(lines(b,'HUMANWALK '))==states(lines(c,'HUMANWALK ')) and len(lines(c,'HUMANWALK '))==31
 changed=0;pixels=0;oldspan=[];newspan=[]
 for f in sorted(b.glob('*.ppm')):
  x,y,u,v=[img(d/f.name) for d in (b,c,o,n)];assert np.array_equal(u,v),f
  m=np.any(x!=y,axis=2);so=np.any(x!=u,axis=2);sn=np.any(y!=v,axis=2)
  assert not np.any(m&~(so|sn)),f
  assert np.array_equal(x[:44,:85],y[:44,:85]),f
  if any(k in f.name for k in ('idle','stop','land')):assert not m.any(),f
  if 'stride' in f.name:oldspan.append(foot_span(x,so));newspan.append(foot_span(y,sn))
  changed+=bool(m.any());pixels+=int(m.sum())
 assert changed==24 and pixels==173126 and max(oldspan)==44 and max(newspan)==66
 print(f'PASS {fmt}: 31 actual fixed-frame motion views, {changed} change only on model support ({pixels} pixels); idle/stop/land, root, collision, HUD exact. Native side footwear span {max(oldspan)} -> {max(newspan)} pixels, not source fidelity percent')
 assert sum(l.startswith('PASS') for l in (a.capture_root/f'test-{fmt}.log').read_text().splitlines())==240
 for m,tag,num in [('escortpacket','PACKET ',2816),('escortfirstpacket','PACKET ',256),('sandplant','SANDPACKET ',256),('sandrock','SANDROCKPACKET ',256)]:
  b=a.baseline/f'{m}-{fmt}';c=a.capture_root/f'{m}-{fmt}'
  old=lines(b,tag);new=lines(c,tag);assert len(old)==len(new)==num
  for x,y in zip(old,new):
   assert x.split(' bytes ')[0]==y.split(' bytes ')[0] and int(y.split(' drop ')[-1].split()[0])==0,(m,x,y)
  assert re.findall(r'600 VBlanks updates (\d+)',(b/'trace.log').read_text())==re.findall(r'600 VBlanks updates (\d+)',(c/'trace.log').read_text())
  print(f'PASS {fmt} {m}: {num} matched logic/stress records, zero rejected GPU submissions, benchmark update counts retained')
paths=sorted(x for x in a.capture_root.glob('*.ppm') if (a.baseline/x.name).is_file());assert len(paths)>100
diff=[x.name for x in paths if x.read_bytes()!=(a.baseline/x.name).read_bytes()]
assert diff and all(v.startswith(('day-','sand-','fire-','escort-','moon-')) for v in diff),diff
print(f'PASS {len(paths)-len(diff)} matching unrelated full-suite frames identical; {len(diff)} intentional shared-human moving captures change; wing and cat exact')

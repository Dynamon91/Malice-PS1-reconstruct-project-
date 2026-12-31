"""Actual native actor-only proof of the distinct bright angular encounter."""
from pathlib import Path
import argparse,hashlib,re
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ['baseline','old_marker','new_marker','old_off','new_off']:p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v081/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,default=Path('release/v082/prep/original-psx_harness.c'))
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--source-frames',type=Path)
p.add_argument('--skip-full',action='store_true')
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(old)==set(new) and {k for k in old if old[k]!=new[k]}=={'escort_scene.h'}
def split(s):
 i=s.index('static void escort_foe_draw(void){');j=s.index('static void escort_pink(',i)
 if '/* C1357.25/1370.00/1370.50:' in s:i=s.index('/* C1357.25/1370.00/1370.50:')
 return s[:i],s[i:j],s[j:]
s=(a.source_baseline/'escort_scene.h').read_text();n=(a.source_current/'escort_scene.h').read_text()
o=split(s);v=split(n)
assert o[0]==v[0] and o[2]==v[2] and o[1]!=v[1]
assert 'if(player.z<2440||!escort_foe_stage)return;' in v[1]
assert 'int x=escort_foe_x,z=escort_foe_z,y=-325+mul(22,isin(g_trace.frames*109)),f=mul(34,isin(g_trace.frames*390));' in v[1]
assert 'unsigned hot=escort_foe_flash;' in v[1]
print('PASS only the distinct bright form draw changes; pale follower, paths, contact, flash timing, bob/flap and all other source retained')
h=a.old_harness.read_text();q=a.new_harness.read_text()
start=' if(argc>4&&!strcmp(argv[4],"escortfoe")){';end=' if(argc>4&&!strcmp(argv[4],"menuatlas")){'
assert q.count(start)==1 and q[:q.index(start)]==h[:h.index(end)] and q[q.index(end):]==h[h.index(end):]
print('PASS only optional controller capture mode added; original 240 route statements exact')
for base,original,mark,off in [(a.source_baseline,s,a.old_marker.parent/'src',a.old_off.parent/'src'),(a.source_current,n,a.new_marker.parent/'src',a.new_off.parent/'src')]:
 b=files(base)
 for d in (mark,off):
  m=files(d);assert set(b)==set(m) and {k for k in b if b[k]!=m[k]}=={'escort_scene.h'}
 pre,fn,post=split(original)
 assert (mark/'escort_scene.h').read_text()==pre+re.sub(r'0x[0-9a-f]{6}','0xff00ff',fn)+post
 assert (off/'escort_scene.h').read_text()==original.replace('escort_foe_draw();','/* diagnostic: suppress only this draw */')
print('PASS four independent marker/off binaries change only the requested draw')
def rgb(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def marker(im):
 r,g,b=im.transpose(2,0,1);return (r>=200)&(b>=200)&(g<=24)
def slate(im,mask):
 r,g,b=im.transpose(2,0,1);return mask&(b>1.3*r)&(b>1.05*g)&(r>20)&(b<190)
def teal(im,mask):
 r,g,b=im.transpose(2,0,1);return mask&(g>1.15*r)&(b>1.15*r)&(g>65)&(b>65)
def comps(mask):
 cells=set(zip(*np.where(mask)));sizes=[]
 while cells:
  stack=[cells.pop()];out=[]
  while stack:
   y,x=stack.pop();out.append((y,x))
   for dy,dx in [(-1,0),(1,0),(0,1),(0,-1),(-1,-1),(-1,1),(1,-1),(1,1)]:
    v=(y+dy,x+dx)
    if v in cells:cells.remove(v);stack.append(v)
  y,x=np.array(out).T;sizes.append((len(out),int(x.max()-x.min()+1),int(y.max()-y.min()+1)))
 return sorted(sizes,reverse=True)
def trace(d):return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith('ESCORTFOE ')]
def bench(d):return next(l for l in (d/'trace.log').read_text().splitlines() if l.startswith('PASS ESCORTFOE 600'))
if a.source_frames:
 for f in ['C1357.25.png','C1370.00.png','C1370.50.png','C1379.75.png']:
  assert rgb(a.source_frames/f).shape==(480,640,3)
 print('SOURCE C1357.25 frontal plate and pale panels; C1370.00/1370.50 flaring gold shell; independent C1379.75 side view; original hidden topology unknown')
for fmt in ['exe','cue']:
 roots=(a.baseline,a.capture_root,a.old_marker,a.new_marker,a.old_off,a.new_off)
 dirs=[p/f'escortfoe-{fmt}' for p in roots];b,c,om,nm,oo,no=dirs
 rows=[trace(d) for d in dirs]
 assert len(rows[0])==12 and all(x==rows[0] for x in rows)
 assert bench(b)==bench(om)=='PASS ESCORTFOE 600 VBlanks updates 100 max polygons 2056 overflow 0'
 assert bench(c)==bench(nm)=='PASS ESCORTFOE 600 VBlanks updates 100 max polygons 2101 overflow 0'
 assert bench(oo)==bench(no)=='PASS ESCORTFOE 600 VBlanks updates 100 max polygons 2016 overflow 0'
 total=0;changed=0
 fs=sorted(b.glob('*.ppm'));assert len(fs)==12
 for f in fs:
  x,y,z,q,h,k=[rgb(d/f.name) for d in dirs]
  assert np.array_equal(h,k)
  diff=(x!=y).any(2);u=(x!=h).any(2)|(y!=k).any(2)
  assert not (diff&~u).any() and not (diff&~(marker(z)|marker(q))).any()
  total+=int(diff.sum());changed+=int(diff.any())
  for d,im in zip(roots,(x,y,z,q,h,k)):
   assert np.array_equal(im,rgb(d/f'escortfoe-{"cue" if fmt=="exe" else "exe"}'/f.name))
 assert total==22504 and changed==11
 print(f'PASS {fmt}: 12 matched real-controller views; 11 changed and one pre-encounter exact; all 22,504 changes confined to actual marker and actor-on/off support; actor-off backgrounds exact')
 for name,expected in [('first-72',((78,14,10),(749,26,45),0,563)),('second-approach',((46,11,7),(491,21,37),0,384))]:
  f=f'escortfoe-{name}.ppm';x,y=rgb(b/f),rgb(c/f);h,k=rgb(oo/f),rgb(no/f)
  m=(x!=h).any(2);n=(y!=k).any(2)
  vals=(comps(slate(x,m))[0],comps(slate(y,n))[0],int(teal(x,m).sum()),int(teal(y,n).sum()))
  assert vals==expected,(name,vals)
  print(f'PASS {fmt} {name}: local largest slate region {vals[0][1]}×{vals[0][2]} -> {vals[1][1]}×{vals[1][2]}, teal-class pixels {vals[2]} -> {vals[3]} (not global fidelity)')
 print(f'PASS {fmt}: dedicated 100/600 VBlank updates retained; peak polygons 2056 -> 2101, zero overflow, same contact/Bat/5-to-4 health trace')
if not a.skip_full:
 for fmt in ['exe','cue']:
  log=(a.capture_root/f'test-{fmt}.log').read_text()
  assert sum(l.startswith('PASS') for l in log.splitlines())==240
  for phrase in ('PASS C witch 600 VBlanks, updates 300 max polygons 1287 overflow 0','PASS C pond 600 VBlanks, updates 300 max polygons 934 overflow 0','PASS C daylight 600 VBlanks updates 150 max polygons 1437 overflow 0','PASS C pale winged form flutters near Alice during movement','PASS C first bright winged encounter and red reaction, HUD stays 5/5','PASS C second encounter produces observed 5/5 to 4/5 change','PASS C selector replay restores escort opening and all local state'):
   assert phrase in log,phrase
  print(f'PASS {fmt}: 240 controls and prior budgets retained')

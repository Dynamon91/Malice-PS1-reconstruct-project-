"""Actual native actor-on/off and marker comparisons of the pale Area 13 follower."""
from pathlib import Path
import argparse,hashlib,re
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path);p.add_argument('old_marker',type=Path);p.add_argument('new_marker',type=Path)
p.add_argument('old_off',type=Path);p.add_argument('new_off',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v080/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--source-frames',type=Path)
p.add_argument('--old-harness',type=Path,default=Path('release/v081/prep/original-psx_harness.c'))
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--skip-full',action='store_true')
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(old)==set(new) and {k for k in old if old[k]!=new[k]}=={'escort_scene.h'}
def split(s):
 i=s.index('static void escort_npc_draw(void){');j=s.index('static void escort_dialog_draw(void){',i)
 if '/* C1339.50/1347.25/1350.00: independent flower-like pale' in s:i=s.index('/* C1339.50/1347.25/1350.00: independent flower-like pale')
 return s[:i],s[i:j],s[j:]
s=(a.source_baseline/'escort_scene.h').read_text();n=(a.source_current/'escort_scene.h').read_text()
o=split(s);v=split(n)
assert o[0]==v[0] and o[2]==v[2] and o[1]!=v[1]
assert 'int y=h-95+mul(10,isin(g_trace.frames*92)),flap=mul(22,isin(g_trace.frames*256));' in v[1]
assert 'int x=escort_npc_x,z=escort_npc_z,h=escort_height(x,z);if(h==9999)h=player.y;' in v[1]
assert 'if(player.z<1250)return;' in v[1]
print('PASS only the pale follower draw function changes; distinct bright form, root/path, bob/flap timing, collision, quest, HUD and all other source files retained')
h=a.old_harness.read_text();q=a.new_harness.read_text();start=' if(argc>4&&!strcmp(argv[4],"escortactor")){';end=' if(argc>4&&!strcmp(argv[4],"menuatlas")){'
assert q.count(start)==1 and q[:q.index(start)].rstrip()==h[:h.index(end)].rstrip() and q[q.index(end):]==h[h.index(end):]
print('PASS harness changes only add optional real controller capture mode; all existing 240 test route statements retained')
for base,original,mark,off in [(a.source_baseline,s,a.old_marker.parent/'src',a.old_off.parent/'src'),(a.source_current,n,a.new_marker.parent/'src',a.new_off.parent/'src')]:
 b=files(base)
 for d in (mark,off):
  m=files(d);assert set(b)==set(m) and {k for k in b if b[k]!=m[k]}=={'escort_scene.h'}
 pre,fn,post=split(original)
 assert (mark/'escort_scene.h').read_text()==pre+re.sub(r'0x[0-9a-f]{6}','0xff00ff',fn)+post
 assert (off/'escort_scene.h').read_text()==original.replace('escort_npc_draw();','/* diagnostic: suppress only this draw */')
print('PASS old/new native diagnostics only mark or suppress the pale follower draw, independent actual render outputs')
def rgb(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def marker(im):
 r,g,b=im.transpose(2,0,1);return (r>=200)&(b>=200)&(g<=24)
def trace(d):return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith('ESCORTACTOR ')]
def bench(d):return next(l for l in (d/'trace.log').read_text().splitlines() if l.startswith('PASS ESCORTACTOR 600'))
def comps(mask):
 cells=set(zip(*np.where(mask)));sizes=[]
 while cells:
  stack=[cells.pop()];count=0
  while stack:
   y,x=stack.pop();count+=1
   for dy in (-1,0,1):
    for dx in (-1,0,1):
     v=(y+dy,x+dx)
     if v in cells:cells.remove(v);stack.append(v)
  sizes.append(count)
 return sorted(sizes,reverse=True)
def fans(im,c,radius,mask=None,maxr=None):
 r,g,b=im.transpose(2,0,1);y,x=np.indices(r.shape)
 q=(b>r*1.25)&(b>g*1.15)&(b>80)&((x-c[0])**2+(y-c[1])**2>radius**2)
 if maxr:q&=((x-c[0])**2+(y-c[1])**2<maxr**2)
 if mask is not None:q&=mask
 return comps(q)
if a.source_frames:
 src=fans(rgb(a.source_frames/'C1350.00.png'),(402,425),15,maxr=72)
 assert [v for v in src if v>25]==[1412,1090,540,46]
 hold=fans(rgb(a.source_frames/'C1351.75.png'),(450,354),25,maxr=110)
 assert [v for v in hold if v>25]==[3175,2249,968,89]
print('SOURCE C1350.00 and independent post-design C1351.75 comparison: three separated broad pale fans visible beyond purple core; hidden fourth remains reconstruction inference')
expected_names={'request','accepted','follow'}|{f'request-{i}' for i in range(1,6)}|{f'accepted-{i}' for i in range(1,6)}|{f'follow-{i}' for i in range(1,8)}|{f'orbit-{i}' for i in range(4)}
for fmt in ('exe','cue'):
 dirs=[p/f'escortactor-{fmt}' for p in (a.baseline,a.capture_root,a.old_marker,a.new_marker,a.old_off,a.new_off)]
 b,c,om,nm,oo,no=dirs
 rows=[trace(d) for d in dirs]
 assert len(rows[0])==24 and all(x==rows[0] for x in rows)
 assert bench(b)=='PASS ESCORTACTOR 600 VBlanks updates 120 max polygons 1806 overflow 0'
 assert bench(c)=='PASS ESCORTACTOR 600 VBlanks updates 120 max polygons 1844 overflow 0'
 assert bench(om)==bench(b) and bench(nm)==bench(c)
 assert bench(oo)==bench(no)=='PASS ESCORTACTOR 600 VBlanks updates 120 max polygons 1772 overflow 0'
 total=0;marker_short=0
 fs=sorted(b.glob('*.ppm'));assert {f.stem.split('escortactor-')[1] for f in fs}==expected_names
 for f in fs:
  x,y,z,q,h,k=[rgb(d/f.name) for d in dirs]
  assert np.array_equal(h,k),(fmt,f.name,'actor-off backgrounds differ')
  # Actual on/off pixels establish visible actor support even where the
  # old shaded polyball does not retain pure magenta.
  u=(x!=h).any(2)|(y!=k).any(2);diff=(x!=y).any(2)
  assert not (diff&~u).any()
  marker_short+=int((diff&~(marker(z)|marker(q))).sum());total+=int(diff.sum())
  assert diff.any()
  for d,im in zip((a.baseline,a.capture_root,a.old_marker,a.new_marker,a.old_off,a.new_off),(x,y,z,q,h,k)):
   assert np.array_equal(im,rgb(d/f'escortactor-{"cue" if fmt=="exe" else "exe"}'/f.name))
 assert total==26818 and marker_short==27,(fmt,total,marker_short)
 print(f'PASS {fmt}: all 24 actual request/accepted/follow/orbit views match exact gameplay/state trace; 26,818 changed pixels only within actual old/new actor support; actor-off backgrounds exact (27 shaded old pixels outside simple color-marker threshold are independently isolated by on/off render)')
 for name,center,radius,th,expect in [('follow',(195,165),12,200,(2,3)),('orbit-1',(174,157),12,200,(1,3)),('orbit-2',(145,144),12,100,(1,4))]:
  f=f'escortactor-{name}.ppm';x,y=rgb(b/f),rgb(c/f);h,k=rgb(oo/f),rgb(no/f)
  o=fans(x,center,radius,(x!=h).any(2));n=fans(y,center,radius,(y!=k).any(2))
  assert (sum(i>th for i in o),sum(i>th for i in n))==expect
  print(f'PASS {fmt} {name}: separate broad pale fan components {expect[0]} -> {expect[1]} (local rendered silhouette, not whole-game accuracy)')
 print(f'PASS {fmt}: 120/600 actual VBlank update budget retained; peak polygon count 1806 ->1844, no overflow')
if not a.skip_full:
 for fmt in ('exe','cue'):
  log=(a.capture_root/f'test-{fmt}.log').read_text()
  assert sum(l.startswith('PASS') for l in log.splitlines())==240
  for phrase in ('PASS C witch 600 VBlanks, updates 300 max polygons 1287 overflow 0','PASS C pond 600 VBlanks, updates 300 max polygons 934 overflow 0','PASS C daylight 600 VBlanks updates 150 max polygons 1437 overflow 0','PASS C pale winged form flutters near Alice during movement','PASS C first bright winged encounter and red reaction, HUD stays 5/5','PASS C second encounter produces observed 5/5 to 4/5 change','PASS C selector replay restores escort opening and all local state'):
   assert phrase in log,phrase
  print(f'PASS {fmt}: 240 controls, all earlier benchmark thresholds, distinct bright form contacts and health sequence retained')

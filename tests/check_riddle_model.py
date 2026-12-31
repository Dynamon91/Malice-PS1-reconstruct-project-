"""Actual native riddle model visual support and preserved game timing."""
from pathlib import Path
import argparse,hashlib,re
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','route_baseline','old_off','new_off'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,required=True)
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,required=True)
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
b,n=files(a.source_baseline),files(a.source_current)
assert set(b)==set(n) and {k for k in b if b[k]!=n[k]}=={'day_intro.h'}
s=(a.source_baseline/'day_intro.h').read_text();t=(a.source_current/'day_intro.h').read_text()
i=s.index('static void intro_pirate');j=t.index('/* Independently authored angular skull')
assert s[:i]==t[:j] and s[s.index('static void intro_torch'):]==t[t.index('static void intro_torch'):]
h=a.old_harness.read_text();q=a.new_harness.read_text();i=q.index(' if(argc>4&&!strcmp(argv[4],"riddlepose")){');j=q.index(' if(argc>4&&!strcmp(argv[4],"escortactor")){',i)
assert h==q[:i]+q[j:]
print('PASS only riddle visual model body and optional actual controller route change; environment, original controls, collision, cue and other source exact')
def img(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def lines(d,tag):return [x for x in (d/'trace.log').read_text().splitlines() if x.startswith(tag)]
def states(l):return [x.split(' packetbytes ')[0] for x in l]
def exact_frames(b,c,pattern='*.ppm'):
 fs=sorted(b.glob(pattern));assert fs
 assert {f.name for f in fs}=={f.name for f in c.glob(pattern)}
 for f in fs:assert (c/f.name).read_bytes()==f.read_bytes(),f
 return len(fs)
for fmt in ('exe','cue'):
 assert sum(l.startswith('PASS') for l in (a.capture_root/f'test-{fmt}.log').read_text().splitlines())==240
 b,c,o,n=[d/f'riddlepose-{fmt}' for d in (a.route_baseline,a.capture_root,a.old_off,a.new_off)]
 assert states(lines(b,'RIDDLEPOSE '))==states(lines(c,'RIDDLEPOSE ')) and len(lines(c,'RIDDLEPOSE '))==455
 assert lines(b,'RIDDLEEND ')==lines(c,'RIDDLEEND ')==['RIDDLEEND VBlanks 1020 updates 455 frames 455 peak 53052 overflow 0']
 assert states(lines(o,'RIDDLEPOSE '))==states(lines(n,'RIDDLEPOSE '))
 assert all(x.endswith('drop 0') for x in lines(c,'RIDDLEPOSE '))
 ns=[{f.name for f in d.glob('*.ppm')} for d in (b,c,o,n)]
 assert ns[0]==ns[1] and len(ns[0])==409 and ns[2]==ns[3] and len(ns[2])==678
 names=sorted(set.intersection(*ns));assert len(names)==268
 changed=pixels=0
 for f in names:
  x,y,u,v=[img(d/f) for d in (b,c,o,n)]
  assert np.array_equal(u,v),f
  m=np.any(x!=y,axis=2);so=np.any(x!=u,axis=2);sn=np.any(y!=v,axis=2)
  assert not np.any(m&~(so|sn)),f
  changed+=int(m.any());pixels+=int(m.sum())
 assert changed==268 and pixels==824681
 print(f'PASS {fmt}: 455 matched actual updates, exact 1020 VBlank transition and zero rejects; 268 same-tick diagnostic/model views with {pixels} changes solely on skeletal actor; neutral background exact')
 for mode,tag,num in [('escortpacket','PACKET ',2816),('escortfirstpacket','PACKET ',256),('sandplant','SANDPACKET ',256),('sandrock','SANDROCKPACKET ',256),('sandlight','SANDLIGHTPACKET ',256),('firecorridor','FIREPACKET ',512),('fireleaf','FIRELEAFPACKET ',256),('fireoverhead','FIREOVERHEADPACKET ',256),('mooncorridor','MOONPACKET ',768)]:
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}'
  assert lines(b,tag)==lines(c,tag) and len(lines(c,tag))==num
  assert exact_frames(b,c)>0
  print(f'PASS {fmt}: {mode} {num} earlier stress records and captures exact')
 for m in ['humanexact','humanwalk','moonload','sandrocklate','fireboundary','witchactor','witch-idle']:
  assert exact_frames(a.baseline/f'{m}-{fmt}',a.capture_root/f'{m}-{fmt}')>0
 print(f'PASS {fmt}: current human, witch, moon load and other side route images unchanged')
paths=sorted(x for x in a.capture_root.glob('*.ppm') if (a.baseline/x.name).is_file());assert len(paths)>=320
diff=[x.name for x in paths if x.read_bytes()!=(a.baseline/x.name).read_bytes()]
assert set(diff)=={'day-riddle-first.ppm','day-riddle-second.ppm','day-riddle-pan.ppm'},diff
print(f'PASS {len(paths)-len(diff)} matching unrelated full-suite frames identical; {len(diff)} intentional riddle-visible changes')

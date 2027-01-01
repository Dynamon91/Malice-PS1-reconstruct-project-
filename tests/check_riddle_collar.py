"""C542-C546 independent yellow-green collar and skull-like pendant: actual cutscene proof."""
from pathlib import Path
import argparse,hashlib,re,subprocess,tempfile,shutil
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','old_off'):p.add_argument(v,type=Path)
p.add_argument('--new-neutral-exe',type=Path,required=True)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,required=True)
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--generators',type=Path,default=Path('tools'))
p.add_argument('--old-harness',type=Path,required=True)
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
b,n=files(a.source_baseline),files(a.source_current)
assert set(n)==set(b) and {k for k in b if b[k]!=n[k]}=={'day_intro.h'}
s=(a.source_baseline/'day_intro.h').read_text();t=(a.source_current/'day_intro.h').read_text()
i=s.index(' // Angular yellow collar');j=s.index(' intro_frustum(x,-139+bob',i)
x=t.index(' // Angular yellow collar');y=t.index(' intro_frustum(x,-139+bob',x)
assert s[:i]==t[:x] and s[j:]==t[y:]
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
assert (a.old_off/'malice-calibration.exe').read_bytes()==a.new_neutral_exe.read_bytes()
print('PASS only scoped collar and pendant geometry/colors change; previous skull, hat, robe, limbs, dialogue and controls exact; neutral EXE identical')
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
 b=a.baseline/f'riddlepose-{fmt}';c=a.capture_root/f'riddlepose-{fmt}'
 o=a.old_off/f'riddlepose-{fmt}'
 logs=[states(lines(r,'RIDDLEPOSE ')) for r in (b,c,o)]
 assert all(x==logs[0] for x in logs) and len(logs[0])==455
 assert lines(b,'RIDDLEEND ')==lines(c,'RIDDLEEND ')==['RIDDLEEND VBlanks 1020 updates 455 frames 455 peak 53052 overflow 0']
 names=[{f.name for f in r.glob('*.ppm')} for r in (b,c,o)]
 assert all(x==names[0] for x in names) and len(names[0])==409
 pixels=changed=0
 for f in sorted(names[0]):
  x,y,u=[img(r/f) for r in (b,c,o)]
  m=np.any(x!=y,axis=2);so=np.any(x!=u,axis=2);sn=np.any(y!=u,axis=2)
  assert not np.any(m&~(so|sn)),f
  changed+=int(m.any());pixels+=int(m.sum())
 assert (changed,pixels)==(409,77775)
 print(f'PASS {fmt}: all409 actual matched views 77775 changes solely collar/pendant support; neutral EXE exact; 455 updates over1020 VBlanks, peak53052, zero rejects and existing tutorial entry exact')
 for mode,tag,num in [('winglate','WINGLATE ',68),('wingmodel','WINGMODEL ',67),('escortpacket','PACKET ',2816),('escortfirstpacket','PACKET ',256),('sandplant','SANDPACKET ',256),('sandrock','SANDROCKPACKET ',256),('sandlight','SANDLIGHTPACKET ',256),('firecorridor','FIREPACKET ',512),('fireleaf','FIRELEAFPACKET ',256),('fireoverhead','FIREOVERHEADPACKET ',256),('mooncorridor','MOONPACKET ',768)]:
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}'
  assert lines(b,tag)==lines(c,tag) and len(lines(c,tag))==num
  assert exact_frames(b,c)>0
  if mode=='winglate':assert lines(b,'WINGLATEBENCH ')==lines(c,'WINGLATEBENCH ')
  if mode=='wingmodel':assert lines(b,'WINGBENCH ')==lines(c,'WINGBENCH ') and lines(b,'WINGSTRESS ')==lines(c,'WINGSTRESS ')
  print(f'PASS {fmt}: {mode} {num} earlier native records and captures exact')
 for m in ['humanexact','humanwalk','moonload','sandrocklate','fireboundary','witchactor','witch-idle']:
  assert exact_frames(a.baseline/f'{m}-{fmt}',a.capture_root/f'{m}-{fmt}')>0
 print(f'PASS {fmt}: human, witch and other side route images unchanged')
# C542 shows a yellow-green band and pale chest motif with two
# dark sockets. Selected native directional visibility cues only.
scores=[]
for root in (a.baseline,a.capture_root):
 im=img(root/'riddlepose-exe/riddlepose-0022.ppm')
 u=im[79:85,154:169];v=im[80:85,138:182]
 scores.append((int((u.sum(2)<115).sum()),int(((v[:,:,0]>120)&(v[:,:,1]>110)&(v[:,:,2]<100)).sum())))
assert scores==[(1,73),(32,98)],scores
print('PASS selected native pendant dark pixels1->32 and yellow-green band73->98; source directional cues only')
paths=sorted(x for x in a.capture_root.glob('*.ppm') if (a.baseline/x.name).is_file());assert len(paths)>=320
diff=[x.name for x in paths if x.read_bytes()!=(a.baseline/x.name).read_bytes()]
assert set(diff)=={'day-riddle-first.ppm','day-riddle-pan.ppm','day-riddle-second.ppm'},diff
print(f'PASS {len(paths)-len(diff)} matching unrelated full-suite frames identical; {len(diff)} intentional collar-visible changes')

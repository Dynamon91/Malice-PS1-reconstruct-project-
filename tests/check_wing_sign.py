"""Actual native 6/1/1 warning plank and lettering; visibility and neutral support."""
from pathlib import Path
import argparse,hashlib,re,tempfile,shutil,subprocess
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','route_baseline','old_off','new_off','old_rider','new_rider'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,required=True)
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,required=True)
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
b,n=files(a.source_baseline),files(a.source_current)
assert set(n)==set(b) and {k for k in b if b[k]!=n[k]}=={'wing_scene.h','wing_late_textures.h'}
s=(a.source_baseline/'wing_scene.h').read_text();t=(a.source_current/'wing_scene.h').read_text()
i=s.index('static void wing_danger(int x,int z)');j=s.index('/* C247: bright angular red heart',i)
x=t.index('/* C240: irregular lime-yellow warning plank',i);y=t.index('/* C247: bright angular red heart',x)
assert s[:i]==t[:x] and s[j:]==t[y:]
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
def decode(p):
 s=(p/'wing_late_textures.h').read_text()
 i=s.index('static const uint16_t wing_late_tex_rle');j=s.index('};',i)+2
 data=[int(v,16) for v in re.findall(r'0x[0-9a-fA-F]+',s[i:j])]
 out=[];k=0
 while k<len(data):
  x=data[k];k+=1;n=x&0x7fff
  if x&0x8000:out.extend([data[k]]*n);k+=1
  else:out.extend(data[k:k+n]);k+=n
 assert len(out)==8192
 return np.array(out).reshape(64,128),s[j:].strip()
b,n=decode(a.source_baseline),decode(a.source_current)
assert np.array_equal(b[0][:,:64],n[0][:,:64]) and b[1]==n[1]
assert not np.array_equal(b[0][:,64:],n[0][:,64:])
print('PASS only scoped signs/post and right 64x64 atlas tile change; tunnel/dust words, placements, other geometry, camera, collision, controls exact')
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
 b=a.route_baseline/f'wingmodel-{fmt}';c=a.capture_root/f'wingmodel-{fmt}'
 assert states(lines(b,'WINGMODEL '))==states(lines(c,'WINGMODEL '))
 assert lines(b,'WINGBENCH ')==lines(c,'WINGBENCH ') and lines(b,'WINGSTRESS ')==lines(c,'WINGSTRESS ')
 o=a.old_off/f'winglate-{fmt}'/'build';n=a.new_off/f'winglate-{fmt}'/'build'
 early=[];total=0
 for f in sorted(b.glob('*.ppm')):
  x,y,u,v=[img(d/f.name) for d in (b,c,o,n)];assert np.array_equal(u,v),f
  m=np.any(x!=y,axis=2)
  assert not np.any(m&~(np.any(x!=u,axis=2)|np.any(y!=v,axis=2))),f
  if m.any():early.append(f.name);total+=int(m.sum())
 assert early==['wingmodel-advance-184.ppm','wingmodel-limit.ppm'] and total==891
 print(f'PASS {fmt}: 65 of 67 earlier views exact; two at sign approach have 891 changes only sign support, states and pace retained')
 r0=a.route_baseline/f'winglate-{fmt}';r1=a.capture_root/f'winglate-{fmt}'
 o=a.old_off/f'winglate-{fmt}';n=a.new_off/f'winglate-{fmt}'
 ro=a.old_rider/f'winglate-{fmt}';rn=a.new_rider/f'winglate-{fmt}'
 logs=[states(lines(x,'WINGLATE ')) for x in (r0,r1,o,n,ro,rn)]
 assert all(x==logs[0] for x in logs) and len(logs[0])==68
 assert all(x.endswith('drop 0') for x in lines(r1,'WINGLATE '))
 assert lines(r0,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 1110 peak 42152 overflow 0']
 assert lines(r1,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 1110 peak 42072 overflow 0']
 names=[{f.name for f in d.glob('winglate-*.ppm')} for d in (r0,r1,o,n,ro,rn)]
 assert all(x==names[0] for x in names) and len(names[0])==68
 pixels=changed=oldarea=newarea=lost=added=same=0
 for f in sorted(names[0]):
  x,y,u,v,p,q=[img(d/f) for d in (r0,r1,o,n,ro,rn)]
  assert np.array_equal(u,v),f
  m=np.any(x!=y,axis=2);so=np.any(x!=u,axis=2);sn=np.any(y!=v,axis=2)
  assert not np.any(m&~(so|sn)),f
  pixels+=int(m.sum());changed+=int(m.any())
  a0=np.any(x!=p,axis=2);a1=np.any(y!=q,axis=2)
  oldarea+=int(a0.sum());newarea+=int(a1.sum());lost+=int((a0&~a1).sum());added+=int((a1&~a0).sum());same+=int((a0&~a1&np.all(x==y,axis=2)).sum())
  # Disappearing difference-mask support is acceptable only when the
  # actual rendered pixel remains exactly the same color. No visible loss.
  assert not np.any(a0&~a1&np.any(x!=y,axis=2)),f
 assert (pixels,changed,oldarea,newarea,lost,added,same)==(38286,35,441288,441288,0,0,0)
 print(f'PASS {fmt}: 68 late actual views, {changed} intentionally changed, {pixels} changes solely sign support; neutral scenes and all actual gameplay states exact')
 print(f'PASS {fmt}: all 441288 previously visible rider-support pixels retained, no new occlusion')
 print(f'PASS {fmt}: 329 actual moving updates, exactly1110 VBlanks, peak 42152->42072, zero rejects; terminal Continue intact')
 for mode,tag,num in [('escortpacket','PACKET ',2816),('escortfirstpacket','PACKET ',256),('sandplant','SANDPACKET ',256),('sandrock','SANDROCKPACKET ',256),('sandlight','SANDLIGHTPACKET ',256),('firecorridor','FIREPACKET ',512),('fireleaf','FIRELEAFPACKET ',256),('fireoverhead','FIREOVERHEADPACKET ',256),('mooncorridor','MOONPACKET ',768)]:
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}'
  assert lines(b,tag)==lines(c,tag) and len(lines(c,tag))==num
  assert exact_frames(b,c)>0
  print(f'PASS {fmt}: {mode} {num} earlier stress records and captures exact')
 for m in ['humanexact','humanwalk','moonload','sandrocklate','fireboundary','witchactor','witch-idle','riddlepose']:
  assert exact_frames(a.baseline/f'{m}-{fmt}',a.capture_root/f'{m}-{fmt}')>0
 print(f'PASS {fmt}: current human, witch, riddle scene and other side route images unchanged')
paths=sorted(x for x in a.capture_root.glob('*.ppm') if (a.baseline/x.name).is_file());assert len(paths)>=320
diff=[x.name for x in paths if x.read_bytes()!=(a.baseline/x.name).read_bytes()]
assert set(diff)=={'wing-limit.ppm','wing-late-gold.ppm','wing-late-sign.ppm','wing-late-heart.ppm','wing-late-arch.ppm','wing-late-stump.ppm'},diff
print(f'PASS {len(paths)-len(diff)} matching unrelated full-suite frames identical; {len(diff)} intentional sign-visible changes')

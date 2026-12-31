"""Actual native 6/1/1 warm stump bark and olive cut surfaces; scoped verification."""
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
assert set(n)-set(b)=={'wing_stump_texture.h'} and not set(b)-set(n)
assert {k for k in b if b[k]!=n[k]}=={'wing_scene.h'}
s=(a.source_baseline/'wing_scene.h').read_text();t=(a.source_current/'wing_scene.h').read_text()
i=s.index('static void wing_stump(');j=s.index('/* C240:',i)
x=t.index('/* C242: irregular warm bark');y=t.index('/* C240:',x)
pre=t[:x].replace('#include "wing_stump_texture.h"\n','').replace(' RECT stump={768,320,64,64};dialog_upload(&stump,(PackedTexture)PACKED_TEXTURE(wing_stump_tex));\n','')
assert s[:i]==pre and s[j:]==t[y:]
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
# Verify upload is the only new atlas region. No old texture data changes.
z=(a.source_current/'wing_stump_texture.h').read_text()
k=z.index('static const uint16_t wing_stump_tex');q=z.index('};',k)+2
words=[int(x,16) for x in re.findall(r'0x[0-9a-fA-F]+',z[k:q])]
out=[];k=0
while k<len(words):
 v=words[k];k+=1;count=v&0x7fff
 if v&0x8000:out.extend([words[k]]*count);k+=1
 else:out.extend(words[k:k+count]);k+=count
assert len(out)==4096 and 0 not in out
print('PASS only stump mesh/new native 64x64 atlas region changes; prior materials, collision, centers, controls exact')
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
 assert early==['wingmodel-advance-176.ppm','wingmodel-advance-184.ppm','wingmodel-limit.ppm'] and total==660
 print(f'PASS {fmt}: 64 of 67 earlier views exact; three approach views have 660 changes only stump support, states and pace retained')
 r0=a.route_baseline/f'winglate-{fmt}';r1=a.capture_root/f'winglate-{fmt}'
 o=a.old_off/f'winglate-{fmt}';n=a.new_off/f'winglate-{fmt}'
 ro=a.old_rider/f'winglate-{fmt}';rn=a.new_rider/f'winglate-{fmt}'
 logs=[states(lines(x,'WINGLATE ')) for x in (r0,r1,o,n,ro,rn)]
 assert all(x==logs[0] for x in logs) and len(logs[0])==68
 assert all(x.endswith('drop 0') for x in lines(r1,'WINGLATE '))
 assert lines(r0,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 1110 peak 42360 overflow 0']
 assert lines(r1,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 1110 peak 42328 overflow 0']
 names=[{f.name for f in d.glob('winglate-*.ppm')} for d in (r0,r1,o,n,ro,rn)]
 assert all(x==names[0] for x in names) and len(names[0])==68
 pixels=changed=oldarea=newarea=lost=added=same=visible=0
 for f in sorted(names[0]):
  x,y,u,v,p,q=[img(d/f) for d in (r0,r1,o,n,ro,rn)]
  assert np.array_equal(u,v),f
  m=np.any(x!=y,axis=2);so=np.any(x!=u,axis=2);sn=np.any(y!=v,axis=2)
  assert not np.any(m&~(so|sn)),f
  pixels+=int(m.sum());changed+=int(m.any())
  a0=np.any(x!=p,axis=2);a1=np.any(y!=q,axis=2)
  oldarea+=int(a0.sum());newarea+=int(a1.sum());lost+=int((a0&~a1).sum());added+=int((a1&~a0).sum());same+=int((a0&~a1&np.all(x==y,axis=2)).sum())
  # Rider support: a lost difference mask with identical rendered
  # color is not a visible change. The sole changed pixel is on stump support.
  loss=a0&~a1
  assert not np.any(loss&m&~(so|sn)),f
  visible+=int((loss&m).sum())
 assert (pixels,changed,oldarea,newarea,lost,added,same,visible)==(80968,41,441381,441345,44,8,43,1)
 print(f'PASS {fmt}: 68 late actual views, {changed} intentionally changed, {pixels} changes solely stump support; neutral scenes and all actual gameplay states exact')
 print(f'PASS {fmt}: rider support 441381->441345; 44 mask losses (43 exact rendered color, one changed stump-overlap pixel), 8 additions')
 print(f'PASS {fmt}: 329 actual moving updates, exactly1110 VBlanks, peak 42360->42328, zero rejects; terminal Continue intact')
 for mode,tag,num in [('escortpacket','PACKET ',2816),('escortfirstpacket','PACKET ',256),('sandplant','SANDPACKET ',256),('sandrock','SANDROCKPACKET ',256),('sandlight','SANDLIGHTPACKET ',256),('firecorridor','FIREPACKET ',512),('fireleaf','FIRELEAFPACKET ',256),('fireoverhead','FIREOVERHEADPACKET ',256),('mooncorridor','MOONPACKET ',768)]:
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}'
  assert lines(b,tag)==lines(c,tag) and len(lines(c,tag))==num
  assert exact_frames(b,c)>0
  print(f'PASS {fmt}: {mode} {num} earlier stress records and captures exact')
 for m in ['humanexact','humanwalk','moonload','sandrocklate','fireboundary','witchactor','witch-idle','riddlepose']:
  assert exact_frames(a.baseline/f'{m}-{fmt}',a.capture_root/f'{m}-{fmt}')>0
 print(f'PASS {fmt}: current human, witch, riddle scene and other side route images unchanged')
# C242 selected independent source quantiles; compare local visible crops,
# not a global fidelity score or identical viewpoint.
ref={'warm':np.array([[45,3,0],[58,7,0],[76,17,3]]),'top':np.array([[13,15,0],[21,27,0],[32,41,3]])}
coords={'warm':(37,211,91,231),'top':(58,176,93,191)}
scores=[]
for root in (a.route_baseline,a.capture_root):
 im=img(root/'winglate-exe/winglate-advance-0208.ppm')
 score=[]
 for key,(x0,y0,x1,y1) in coords.items():
  values=np.percentile(im[y0:y1,x0:x1].reshape(-1,3),[25,50,75],axis=0)
  score.append(int(np.abs(values-ref[key]).sum()))
 scores.append(score)
assert scores==[[277,1004],[133,89]],scores
print('PASS selected source local RGB distances warm bark 277->133, cut top 1004->89; not overall fidelity')
paths=sorted(x for x in a.capture_root.glob('*.ppm') if (a.baseline/x.name).is_file());assert len(paths)>=320
diff=[x.name for x in paths if x.read_bytes()!=(a.baseline/x.name).read_bytes()]
assert set(diff)=={'wing-limit.ppm','wing-late-arch.ppm','wing-late-stump.ppm','wing-late-sign.ppm','wing-late-gold.ppm'},diff
print(f'PASS {len(paths)-len(diff)} matching unrelated full-suite frames identical; {len(diff)} intentional stump-visible changes')

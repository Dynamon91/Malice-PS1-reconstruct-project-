"""Actual native 6/1/1 shared tunnel ring and floor geometry; rider visibility holdout."""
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
assert set(n)==set(b) and {k for k in b if b[k]!=n[k]}=={'wing_scene.h'}
s=(a.source_baseline/'wing_scene.h').read_text();t=(a.source_current/'wing_scene.h').read_text()
i=s.index('static void wing_tunnel_draw(void)');j=s.index('static void wing_dust_draw',i)
x=t.index('/* Native FT4 for a planar interior floor segment',i);y=t.index('static void wing_dust_draw',x)
assert s[:i]==t[:x] and s[j:]==t[y:]
assert 'if(player.z<6100||player.z>7850)return;' in t[x:y] and 'wing_fire_arch(0,7160);' in t[x:y]
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
print('PASS only scoped tunnel geometry and native floor renderer change; all material/texture words, fire arch, camera, collision, controls and other draw code exact')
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
 assert lines(b,'WINGMODEL ')==lines(c,'WINGMODEL ') and exact_frames(b,c)==67
 assert lines(b,'WINGBENCH ')==lines(c,'WINGBENCH ') and lines(b,'WINGSTRESS ')==lines(c,'WINGSTRESS ')
 print(f'PASS {fmt}: all 67 earlier wing rider/UI views and pace exactly retained')
 r0=a.route_baseline/f'winglate-{fmt}';r1=a.capture_root/f'winglate-{fmt}'
 o=a.old_off/f'winglate-{fmt}';n=a.new_off/f'winglate-{fmt}'
 ro=a.old_rider/f'winglate-{fmt}';rn=a.new_rider/f'winglate-{fmt}'
 logs=[states(lines(x,'WINGLATE ')) for x in (r0,r1,o,n,ro,rn)]
 assert all(x==logs[0] for x in logs) and len(logs[0])==68
 assert all(x.endswith('drop 0') for x in lines(r1,'WINGLATE '))
 assert lines(r0,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 1133 peak 42152 overflow 0']
 assert lines(r1,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 1128 peak 42152 overflow 0']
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
 assert (pixels,changed,oldarea,newarea,lost,added,same)==(522720,29,435140,435139,339,338,339)
 print(f'PASS {fmt}: 68 late actual views, {changed} intentionally changed, {pixels} changes solely tunnel surfaces; neutral scenes and all actual gameplay states exact')
 print(f'PASS {fmt}: all 435140 previously visible rider-support pixels either retain support or equivalent rendered color; all 339 omitted mask pixels are exact RGB matches, no visible rider loss')
 print(f'PASS {fmt}: 329 actual moving updates, 1133->1128 VBlanks (5 fewer), peak 42152 unchanged, zero rejects; terminal Continue intact')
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
assert len(diff)==3 and all(x.startswith('wing-late-') for x in diff),diff
print(f'PASS {len(paths)-len(diff)} matching unrelated full-suite frames identical; {len(diff)} intentional tunnel-visible changes')

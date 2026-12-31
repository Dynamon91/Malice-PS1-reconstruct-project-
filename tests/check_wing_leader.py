"""Actual native 6/1/1 leading form with independent tether visibility proof."""
from pathlib import Path
import argparse,hashlib,re,tempfile,shutil,subprocess
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','route_baseline','old_off','new_off','old_tether','new_tether'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,required=True)
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,required=True)
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
b,n=files(a.source_baseline),files(a.source_current)
assert set(b)==set(n) and {k for k in b if b[k]!=n[k]}=={'wing_scene.h'}
s=(a.source_baseline/'wing_scene.h').read_text();t=(a.source_current/'wing_scene.h').read_text()
i=s.index('static void wing_lead_draw');x=t.index('/* C174/C205/C215/C230: dark, elongated',i)
new=t.index('static void wing_lead_draw',x)
assert s[:i]==t[:x]
s0=s[i:].replace(' moon_polyball(x-30,-86,z,63,0x242421,0x171610);\n moon_polyball(x-26,-151,z-11,37,0x2d241d,0x101212);\n moon_polyball(x-43,-158,z-41,9,0xffffc8,0xffffff);moon_polyball(x-14,-158,z-41,9,0xffffc8,0xffffff);',' wing_leading_form(x,z);')
assert s0==t[new:]
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
print('PASS only local leading form changes; orb, tether, anchors, light field, geometry, controls and other renderers exact')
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
 b,c,o,n=[d/f'wingmodel-{fmt}' for d in (a.route_baseline,a.capture_root,a.old_off,a.new_off)]
 logs=[states(lines(x,'WINGMODEL ')) for x in (b,c,o,n)]
 assert all(x==logs[0] for x in logs) and len(logs[0])==67
 assert all(x.endswith('drop 0') for x in lines(c,'WINGMODEL '))
 assert lines(b,'WINGBENCH ')==['WINGBENCH idle 600 VBlanks updates 200 peak 35192 overflow 0']
 assert lines(c,'WINGBENCH ')==['WINGBENCH idle 600 VBlanks updates 200 peak 41008 overflow 0']
 assert lines(b,'WINGSTRESS ')==['WINGSTRESS 186 sampled advance updates, peak 39576 overflow 0']
 assert lines(c,'WINGSTRESS ')==['WINGSTRESS 186 sampled advance updates, peak 45392 overflow 0']
 names=[{f.name for f in d.glob('*.ppm')} for d in (b,c,o,n)]
 assert all(x==names[0] for x in names) and len(names[0])==67
 pixels=0
 for f in sorted(names[0]):
  x,y,u,v=[img(d/f) for d in (b,c,o,n)]
  assert np.array_equal(u,v),f
  m=np.any(x!=y,axis=2);so=np.any(x!=u,axis=2);sn=np.any(y!=v,axis=2)
  assert not np.any(m&~(so|sn)),f
  pixels+=int(m.sum())
 assert pixels==26906
 print(f'PASS {fmt}: 67 fixed-phase actual matched poses, {pixels} changes solely native leading-form support; neutral backgrounds, orb, tether, HUD and all actual gameplay states exact')
 print(f'PASS {fmt}: idle pace 200/600 VBlanks retained; 186 advance updates zero rejects, peak packet usage 39576->45392')
 # Independently suppress only the luminous tether in each real render.
 # Verify visibility pixel by pixel, not just unchanged endpoint code.
 to=a.old_tether/f'wingmodel-{fmt}';tn=a.new_tether/f'wingmodel-{fmt}'
 assert states(lines(to,'WINGMODEL '))==states(lines(tn,'WINGMODEL '))==logs[0]
 assert {f.name for f in to.glob('*.ppm')}=={f.name for f in tn.glob('*.ppm')}==names[0]
 support=0
 for f in sorted(names[0]):
  x,y,u,v=[img(d/f) for d in (b,c,to,tn)]
  p=np.any(x!=u,axis=2);q=np.any(y!=v,axis=2)
  assert np.array_equal(p,q) and np.array_equal(x[p],y[q]),f
  support+=int(p.sum())
 assert support==2022
 print(f'PASS {fmt}: all {support} visible tether-support pixels exact, including steer, jump, down and recovery; no extra disconnection or visibility loss')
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
assert len(diff)==22 and all(x.startswith('wing-') for x in diff),diff
print(f'PASS {len(paths)-len(diff)} matching unrelated full-suite frames identical; {len(diff)} intentional leading-form-visible changes')

"""Actual native 6/1/1 golden ground motif, neutral support and rider visibility."""
from pathlib import Path
import argparse,hashlib,re,tempfile,shutil,subprocess
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','route_baseline','new_off','old_rider','new_rider'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,required=True)
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,required=True)
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
b,n=files(a.source_baseline),files(a.source_current)
assert set(n)-set(b)=={'wing_gold_floor.h'} and not set(b)-set(n)
assert {k for k in b if b[k]!=n[k]}=={'wing_scene.h'}
s=(a.source_baseline/'wing_scene.h').read_text();t=(a.source_current/'wing_scene.h').read_text()
s=s.replace('#include "wing_late_textures.h"','#include "wing_late_textures.h"\n#include "wing_gold_floor.h"')
s=s.replace('static uint16_t wing_page,wing_late_page,wing_dust_page;','static uint16_t wing_page,wing_late_page,wing_dust_page,wing_gold_floor_page;')
s=s.replace(' day_alice_load();day_combat_load();wing_reset();',' RECT gold={960,256,64,64};dialog_upload(&gold,(PackedTexture)PACKED_TEXTURE(wing_gold_floor_tex));wing_gold_floor_page=getTPage(2,0,960,256);\n day_alice_load();day_combat_load();wing_reset();')
i=s.index('static void wing_late_draw(void)');x=t.index('/* C248: broad golden circular ground motif',i);y=t.index('static void wing_late_draw(void)',x)
assert s[:i]==t[:x]
assert s[i:].replace(' if(player.z<2650)return;\n wing_fire_arch',' if(player.z<2650)return;\n wing_gold_floor_draw();\n wing_fire_arch')==t[y:]
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
print('PASS only scoped golden ground draw and separate wing-only atlas upload change; all other source words, geometry, flame, camera, collision, controls exact')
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
 n=a.new_off/f'winglate-{fmt}'
 ro=a.old_rider/f'winglate-{fmt}';rn=a.new_rider/f'winglate-{fmt}'
 logs=[states(lines(x,'WINGLATE ')) for x in (r0,r1,n,ro,rn)]
 assert all(x==logs[0] for x in logs) and len(logs[0])==68
 assert all(x.endswith('drop 0') for x in lines(r1,'WINGLATE '))
 assert lines(r0,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 1110 peak 42152 overflow 0']
 assert lines(r1,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 1110 peak 42152 overflow 0']
 names=[{f.name for f in d.glob('winglate-*.ppm')} for d in (r0,r1,n,ro,rn)]
 assert all(x==names[0] for x in names) and len(names[0])==68
 pixels=changed=oldarea=newarea=lost=added=same=0
 for f in sorted(names[0]):
  x,y,v,p,q=[img(d/f) for d in (r0,r1,n,ro,rn)]
  assert np.array_equal(x,v),f
  m=np.any(x!=y,axis=2);sn=np.any(y!=v,axis=2)
  assert not np.any(m&~sn),f
  pixels+=int(m.sum());changed+=int(m.any())
  a0=np.any(x!=p,axis=2);a1=np.any(y!=q,axis=2)
  oldarea+=int(a0.sum());newarea+=int(a1.sum());lost+=int((a0&~a1).sum());added+=int((a1&~a0).sum());same+=int((a0&~a1&np.all(x==y,axis=2)).sum())
  # Disappearing difference-mask support is acceptable only when the
  # actual rendered pixel remains exactly the same color. No visible loss.
  assert not np.any(a0&~a1&np.any(x!=y,axis=2)),f
 assert (pixels,changed,oldarea,newarea,lost,added,same)==(141064,7,440025,440025,0,0,0)
 print(f'PASS {fmt}: 68 late actual views, {changed} intentionally changed, {pixels} changes solely golden floor support; neutral scenes and all actual gameplay states exact')
 print(f'PASS {fmt}: all 440025 previously visible rider-support pixels exactly retained, no new occlusion')
 print(f'PASS {fmt}: 329 actual moving updates, exactly1110 VBlanks, peak 42152 unchanged, zero rejects; terminal Continue intact')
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
assert diff==['wing-late-heart.ppm'],diff
print(f'PASS {len(paths)-len(diff)} matching unrelated full-suite frames identical; {len(diff)} intentional golden-floor-visible changes')

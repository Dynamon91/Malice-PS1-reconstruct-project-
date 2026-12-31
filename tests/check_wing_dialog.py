"""Actual native 6/1/1 handwritten tutorial UI with per-row reveal and neutral support."""
from pathlib import Path
import argparse,hashlib,re,tempfile,shutil,subprocess
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','route_baseline','old_off','new_off'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,required=True)
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,required=True)
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--reveal-root',type=Path,required=True)
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
b,n=files(a.source_baseline),files(a.source_current)
assert set(n)-set(b)=={'wing_dialog_font.h'} and not set(b)-set(n)
assert {k for k in b if b[k]!=n[k]}=={'wing_scene.h'}
s=(a.source_baseline/'wing_scene.h').read_text();t=(a.source_current/'wing_scene.h').read_text()
s=s.replace('#include "wing_textures.h"','#include "wing_textures.h"\n#include "wing_dialog_font.h"')
for i in range(1,7):s=s.replace(f'PACKED_TEXTURE(wing_dialog{i}_tex)',f'PACKED_TEXTURE(wing_handwritten_{i}_tex)')
i=s.index('static void wing_tutorial_draw(void)');j=s.index('static void wing_fire_arch',i)
x=t.index('static void wing_tutorial_draw(void)');y=t.index('static void wing_fire_arch',x)
assert s[:i]==t[:x] and s[j:]==t[y:]
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
print('PASS only tutorial glyph data, page load and local UI draw change; all gameplay, 60-VBlank acceptance, other atlases and scene renderers exact')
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
 assert lines(b,'WINGBENCH ')==['WINGBENCH idle 600 VBlanks updates 200 peak 41008 overflow 0']
 assert lines(c,'WINGBENCH ')==['WINGBENCH idle 600 VBlanks updates 200 peak 41112 overflow 0']
 assert lines(b,'WINGSTRESS ')==['WINGSTRESS 186 sampled advance updates, peak 45392 overflow 0']
 assert lines(c,'WINGSTRESS ')==['WINGSTRESS 186 sampled advance updates, peak 45392 overflow 0']
 names=[{f.name for f in d.glob('*.ppm')} for d in (b,c,o,n)]
 assert all(x==names[0] for x in names) and len(names[0])==67
 pixels=changed=0
 for f in sorted(names[0]):
  x,y,u,v=[img(d/f) for d in (b,c,o,n)]
  assert np.array_equal(u,v),f
  m=np.any(x!=y,axis=2)
  assert not m[:150].any() and not m[225:].any(),f
  pixels+=int(m.sum());changed+=int(m.any())
 assert (pixels,changed)==(388567,37)
 print(f'PASS {fmt}: 67 fixed-phase actual matched poses, {pixels} changes solely tutorial band in {changed} views; neutral background and all gameplay states exact')
 print(f'PASS {fmt}: idle pace 200/600 VBlanks retained; 186 advance updates zero rejects, peak 45392 unchanged')
 # Separate real controller route samples every native update on each of
 # six pages. State trace may precede display one frame at page entry.
 r0=a.reveal_root/f'wing-leader-v3-{fmt}';r1=a.reveal_root/f'wing-dialog-v1-{fmt}'
 assert states(lines(r0,'WINGMODEL '))==states(lines(r1,'WINGMODEL ')) and len(lines(r1,'WINGMODEL '))==150
 assert lines(r0,'PASS WINGREVEAL')==lines(r1,'PASS WINGREVEAL')==['PASS WINGREVEAL six actual pages and acceptance, root 0 0 0 run 1']
 n=0
 for f in sorted((r0/'build').glob('*.ppm')):
  m=np.any(img(f)!=img(r1/'build'/f.name),axis=2)
  assert m.any() and not m[:150].any() and not m[225:].any(),f
  n+=int(m.sum())
 assert n==1439174
 widths=[(27,235,222),(197,196,205),(250,160,181),(180,180,158),(190,195,244),(239,256,0)]
 for page,ww in enumerate(widths,1):
  starts=[];ends=[]
  for row,width in enumerate(ww):
   v=[]
   for tick in range(1,25):
    q=img(r1/'build'/f'wingmodel-reveal-{page}-{tick:02d}.ppm')[157+16*row:173+16*row,25:281]
    m=(q[:,:,1]>82)&(q[:,:,2]>82)
    v.append(int(np.where(m)[1].max()+1) if m.any() else 0)
   assert v==sorted(v) and v[-1]==width
   if width:
    starts.append(next(i+1 for i,w in enumerate(v) if w))
    ends.append(next(i+1 for i,w in enumerate(v) if w==width))
  assert all(ends[i]<=starts[i+1] for i in range(len(starts)-1)),(page,starts,ends)
  print(f'PASS {fmt}: page {page} ordered row starts {starts}, completions {ends}, exact line extents {ww}')
 print(f'PASS {fmt}: 150 actual reveal/acceptance views, {n} changes inside tutorial band only; existing acceptance and root transition exact')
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
assert len(diff)==6 and all(x.startswith('wing-') for x in diff),diff
print(f'PASS {len(paths)-len(diff)} matching unrelated full-suite frames identical; {len(diff)} intentional tutorial-visible changes')

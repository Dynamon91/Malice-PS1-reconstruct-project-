"""Actual native handwritten riddle captions and preserved game timing."""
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
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
b,n=files(a.source_baseline),files(a.source_current)
assert set(n)-set(b)=={'day_riddle_font.h'} and set(b)<=set(n)
assert {k for k in b if b[k]!=n[k]}=={'day_scene.h'}
s=(a.source_baseline/'day_scene.h').read_text();t=(a.source_current/'day_scene.h').read_text()
s=s.replace('#include "day_intro_cone_texture.h"','#include "day_intro_cone_texture.h"\n#include "day_riddle_font.h"')
s=s.replace('PACKED_TEXTURE(day_dialog6_tex),PACKED_TEXTURE(day_dialog7_tex)','PACKED_TEXTURE(day_riddle_1_tex),PACKED_TEXTURE(day_riddle_2_tex)')
s=s.replace('static void day_dialog_draw(void){\n if(!day_page)return;','static void day_dialog_draw(void){\n if(!day_page)return;\n if(day_page>=6){day_riddle_draw();return;}')
i=t.index('/* C542--549: three lines progressively appear');j=t.index('static void day_dialog_draw(void){',i)
assert s==t[:i]+t[j:]
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
print('PASS only the two riddle captions and their UI draw path change; other tutorial arrays, environment, character, inputs and timing source exact')
with tempfile.TemporaryDirectory() as d:
 d=Path(d);(d/'src').mkdir();(d/'build').mkdir()
 for name in ['make_day_riddle_font.py','pack_texture.py','make_witch_font.py']:shutil.copy(a.source_current.parent/'tools'/name,d/name)
 subprocess.run(['python',str(d/'make_day_riddle_font.py')],cwd=d,check=True)
 assert (d/'src/day_riddle_font.h').read_bytes()==(a.source_current/'day_riddle_font.h').read_bytes()
print('PASS independently generated handwritten native RGB555 captions exactly reproduced')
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
 assert ns[0]==ns[1]==ns[2]==ns[3] and len(ns[0])==409
 names=sorted(set.intersection(*ns));assert len(names)==409
 changed=pixels=0
 for f in names:
  x,y,u,v=[img(d/f) for d in (b,c,o,n)]
  assert np.array_equal(u,v),f
  m=np.any(x!=y,axis=2);so=np.any(x!=u,axis=2);sn=np.any(y!=v,axis=2)
  assert not np.any(m&~(so|sn)) and not m[:150].any() and not m[225:].any(),f
  changed+=int(m.any());pixels+=int(m.sum())
 assert changed==290 and pixels==6855228
 print(f'PASS {fmt}: 455 matched actual updates, exact 1020 VBlank transition and zero rejects; 409 same-tick diagnostic views, 290 changes limited to caption rectangle ({pixels} pixels); underlying neutral images exact')
 # At a fully revealed first page, two native half-light tiles must
 # reproduce quarter background RGB555 exactly within the quiet lower band.
 f='riddlepose-0250.ppm';q=img(c/f);v=img(n/f);light=(v>>3)>>2;light=(light<<3)|(light>>2)
 assert np.array_equal(q[207:225],light[207:225])
 # The authored strokes exceed quarter-light brightness; check the real
 # native line reveal only after the previous row reaches its full width.
 for pg,lo,hi,widths,expected in [(6,20,315,(254,145,148),(22,88,136)),(7,322,596,(236,220,106),(322,396,470))]:
  starts=[None]*3;last=[0]*3
  for f in sorted(c.glob('*.ppm')):
   tick=int(f.stem.split('-')[-1])
   if not lo<=tick<hi:continue
   x=img(f);m=(x[:,:,2]>80)&(x[:,:,1]>65)&(x[:,:,2]>x[:,:,0]*.85)
   for row in range(3):
    y=157+row*16;yy,xx=np.where(m[y:y+16,24:280])
    if len(xx):
     if starts[row] is None:
      assert all(last[k]==widths[k]-1 for k in range(row))
      starts[row]=tick
     last[row]=max(last[row],int(xx.max()))
  assert tuple(starts)==expected and last==[w-1 for w in widths]
  print(f'PASS {fmt} page{pg}: measured visible line starts {starts}, all previous lines complete before next; final widths {widths}')
 print(f'PASS {fmt}: all 5,760 quiet band pixels match native quarter-light blending')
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
assert set(diff)=={'day-riddle-first.ppm','day-riddle-second.ppm'},diff
print(f'PASS {len(paths)-len(diff)} matching unrelated full-suite frames identical; {len(diff)} intentional caption-visible changes')

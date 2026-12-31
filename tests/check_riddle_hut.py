"""Actual native riddle hut material and preserved game timing."""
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
assert set(n)-set(b)=={'day_intro_hut_texture.h'} and set(b)<=set(n)
assert {k for k in b if b[k]!=n[k]}=={'day_intro.h','day_scene.h'}
s=(a.source_baseline/'day_intro.h').read_text();t=(a.source_current/'day_intro.h').read_text()
assert s[:s.index('static void intro_hut')]==t[:t.index('static Pos intro_front')]
assert s[s.index('static void intro_pyramid'):]==t[t.index('static void intro_pyramid'):]
s=(a.source_baseline/'day_scene.h').read_text();t=(a.source_current/'day_scene.h').read_text()
s=s.replace('#include "day_skull_mesh.h"','#include "day_skull_mesh.h"\n#include "day_intro_hut_texture.h"')
s=s.replace('day_alice_load();day_combat_load();','RECT ih={960,256,64,64};dialog_upload_indexed(&ih,(IndexedTexture)INDEXED_TEXTURE(day_intro_hut_atlas));day_alice_load();day_combat_load();',1)
s=s.replace('day_page=6;day_dialog_load();day_intro_start=(unsigned)VSync(-1);','day_page=6;day_dialog_load();day_page_start--;day_intro_start=(unsigned)VSync(-1)-1; /* retain existing cue phase after the additional synchronized atlas upload */',1)
assert s==t
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
print('PASS only hut model/material, dedicated texture slot, and initial one-tick phase compensation for synchronized upload; no gameplay, character or other renderer change')
with tempfile.TemporaryDirectory() as d:
 d=Path(d);(d/'src').mkdir()
 for name in ['make_intro_hut_atlas.py','pack_indexed.py']:shutil.copy(a.source_current.parent/'tools'/name,d/name)
 subprocess.run(['python',str(d/'make_intro_hut_atlas.py')],cwd=d,check=True)
 assert (d/'src/day_intro_hut_texture.h').read_bytes()==(a.source_current/'day_intro_hut_texture.h').read_bytes()
print('PASS independently generated native RGB555 material exact')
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
  assert not np.any(m&~(so|sn)),f
  changed+=int(m.any());pixels+=int(m.sum())
 assert changed==409 and pixels==2490841
 print(f'PASS {fmt}: 455 matched actual updates, exact 1020 VBlank transition and zero rejects; 409 same-tick diagnostic/model views with {pixels} changes solely on hut support; actor, subtitles, background exact')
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
print(f'PASS {len(paths)-len(diff)} matching unrelated full-suite frames identical; {len(diff)} intentional hut-visible changes')

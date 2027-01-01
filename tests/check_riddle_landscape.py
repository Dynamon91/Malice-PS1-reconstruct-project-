"""C542/C548 independent flanking cliffs: actual cutscene and regression proof."""
from pathlib import Path
import argparse,hashlib,re,subprocess,tempfile,shutil
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','old_off','new_off'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,required=True)
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--generators',type=Path,default=Path('tools'))
p.add_argument('--old-harness',type=Path,required=True)
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
b,n=files(a.source_baseline),files(a.source_current)
assert set(n)-set(b)=={'day_intro_cliff_texture.h','day_intro_scene_atlas.h'} and not set(b)-set(n)
assert {k for k in b if b[k]!=n[k]}=={'day_intro.h','day_scene.h'}
s=(a.source_baseline/'day_intro.h').read_text();t=(a.source_current/'day_intro.h').read_text()
i=t.index('/* C542/548: flanking thick rocky islands');j=t.index('static void day_intro_render',i)
neutral=(t[:i]+t[j:]).replace('intro_scenic_cliff(0);intro_scenic_cliff(1);','day_islet(-860,1300,290,150);day_islet(850,1590,325,230);')
assert neutral==s
s=(a.source_baseline/'day_scene.h').read_text();t=(a.source_current/'day_scene.h').read_text()
neutral=t.replace('#include "day_intro_cliff_texture.h"\n','').replace('#include "day_intro_scene_atlas.h"\n','').replace('RECT ic={960,384,64,64};dialog_upload_indexed(&ic,(IndexedTexture)INDEXED_TEXTURE(day_intro_scene_atlas));','RECT ic={960,384,32,64};dialog_upload_indexed(&ic,(IndexedTexture)INDEXED_TEXTURE(day_intro_cone_atlas));')
assert neutral==s
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
def decode(file,name):
 s=file.read_text()
 def ar(k):
  q=re.search(rf'{k}\[\d+\][^=]*=\{{(.*?)\}};',s,re.S);assert q
  return q.group(1)
 pal=[int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',ar(name+'_palette'))]
 idx=[int(x,16) for x in re.findall(r'0x[0-9a-f]{2}',ar(name+'_indices'))]
 assert max(idx)<len(pal)
 return np.array([pal[k] for k in idx])
old=decode(a.source_baseline/'day_intro_cone_texture.h','day_intro_cone_atlas').reshape(64,32)
cliff=decode(a.source_current/'day_intro_cliff_texture.h','day_intro_cliff_atlas').reshape(64,32)
combined=decode(a.source_current/'day_intro_scene_atlas.h','day_intro_scene_atlas').reshape(64,64)
assert np.array_equal(old,combined[:,:32]) and np.array_equal(cliff,combined[:,32:])
with tempfile.TemporaryDirectory() as d:
 d=Path(d);(d/'src').mkdir();shutil.copy2(a.source_baseline/'day_intro_cone_texture.h',d/'src')
 for f in ('make_intro_cliff_atlas.py','make_intro_scene_atlas.py'):
  subprocess.run(['python',str((a.generators/f).resolve())],cwd=d,check=True)
 for f in ('day_intro_cliff_texture.h','day_intro_scene_atlas.h'):
  assert (d/'src'/f).read_bytes()==(a.source_current/f).read_bytes()
print('PASS new flanking cliff meshes and one added 32x64 indexed atlas half; prior cone words, foreground geometry, dialogue, controls exact')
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
 o=a.old_off/f'riddlepose-{fmt}';n=a.new_off/f'riddlepose-{fmt}'
 logs=[states(lines(r,'RIDDLEPOSE ')) for r in (b,c,o,n)]
 assert all(x==logs[0] for x in logs) and len(logs[0])==455
 assert lines(b,'RIDDLEEND ')==lines(c,'RIDDLEEND ')==['RIDDLEEND VBlanks 1020 updates 455 frames 455 peak 53052 overflow 0']
 names=[{f.name for f in r.glob('*.ppm')} for r in (b,c,o,n)]
 assert all(x==names[0] for x in names) and len(names[0])==409
 pixels=changed=0
 for f in sorted(names[0]):
  x,y,u,v=[img(r/f) for r in (b,c,o,n)]
  assert np.array_equal(u,v),f
  m=np.any(x!=y,axis=2);so=np.any(x!=u,axis=2);sn=np.any(y!=v,axis=2)
  assert not np.any(m&~(so|sn)),f
  changed+=int(m.any());pixels+=int(m.sum())
 assert (changed,pixels)==(409,4850348)
 print(f'PASS {fmt}: all409 actual matched views 4850348 changes solely flanking cliff support; neutral off exact; 455 updates over1020 VBlanks, peak53052, zero rejects and existing tutorial entry exact')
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
# C542 selected right cliff local RGB quantiles, viewpoint differs.
ref=np.array([[23,5,4],[55,23,11],[97,50,20]])
scores=[]
for root in (a.baseline,a.capture_root):
 im=img(root/'riddlepose-exe/riddlepose-0022.ppm')
 scores.append(int(np.abs(np.percentile(im[45:115,267:307].reshape(-1,3),[25,50,75],axis=0)-ref).sum()))
assert scores==[606,109],scores
print('PASS selected right cliff source-local RGB distance606->109; no overall fidelity claim')
paths=sorted(x for x in a.capture_root.glob('*.ppm') if (a.baseline/x.name).is_file());assert len(paths)>=320
diff=[x.name for x in paths if x.read_bytes()!=(a.baseline/x.name).read_bytes()]
assert set(diff)=={'day-riddle-first.ppm','day-riddle-pan.ppm','day-riddle-second.ppm'},diff
print(f'PASS {len(paths)-len(diff)} matching unrelated full-suite frames identical; {len(diff)} intentional panorama changes')

"""Native pillar texture, source-local colors and independent on/off isolation."""
from pathlib import Path
import argparse,hashlib,re,subprocess,tempfile,shutil
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ['baseline','old_off','new_off']:p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v082/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,default=Path('release/v083/prep/original-psx_harness.c'))
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--source-frames',type=Path,default=Path('build/v081-area13-ref'))
p.add_argument('--old-makefile',type=Path,default=Path('release/v083/prep/original-Makefile'))
p.add_argument('--new-makefile',type=Path,default=Path('Makefile'))
p.add_argument('--generator',type=Path,default=Path('tools/make_escort_pillar.py'))
p.add_argument('--packer',type=Path,default=Path('tools/pack_texture.py'))
p.add_argument('--baseline-full',type=Path)
p.add_argument('--skip-full',action='store_true')
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(new)-set(old)=={'escort_pillar_texture.h'} and set(old)<=set(new) and {k for k in old if old[k]!=new[k]}=={'escort_scene.h'}
s=(a.source_baseline/'escort_scene.h').read_text();n=(a.source_current/'escort_scene.h').read_text()
o=s.replace('#include "escort_green_textures.h"','#include "escort_green_textures.h"\n#include "escort_pillar_texture.h"')
o=o.replace(' RECT g={896,256,64,64};',' RECT col={768,320,32,64};dialog_upload(&col,(PackedTexture)PACKED_TEXTURE(escort_pillar_rle));\n RECT g={896,256,64,64};',1)
o=o.replace('escort_quad(ring[j][i],ring[j][k],ring[j+1][i],ring[j+1][k],2);','f_texquad(ring[j][i],ring[j][k],ring[j+1][i],ring[j+1][k],0,64,31,127);',1)
assert o==n
print('PASS only the independent pillar atlas upload and column material UV change; geometry, all other textures, actors, motion, and collision exact')
assert a.new_makefile.read_text()==a.old_makefile.read_text().replace('src/escort_green_textures.h\n','src/escort_green_textures.h src/escort_pillar_texture.h\n')
print('PASS new atlas header explicitly added to Makefile dependency list, correcting reproduced stale incremental build')
with tempfile.TemporaryDirectory() as d:
 d=Path(d);(d/'src').mkdir();(d/'build').mkdir()
 shutil.copy(a.generator,d/'make_escort_pillar.py');shutil.copy(a.packer,d/'pack_texture.py')
 subprocess.run(['python',str(d/'make_escort_pillar.py')],cwd=d,check=True)
 assert (d/'src/escort_pillar_texture.h').read_bytes()==(a.source_current/'escort_pillar_texture.h').read_bytes()
words=[int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',(a.source_current/'escort_pillar_texture.h').read_text())]
decoded=[];i=0
while i<len(words):
 code=words[i];i+=1;k=code&0x7fff;assert k
 if code&0x8000:decoded.extend([words[i]]*k);i+=1
 else:decoded.extend(words[i:i+k]);i+=k
assert len(decoded)==2048 and all(0<x<0x8000 for x in decoded)
print('PASS generator reproduces exactly 2,048 opaque RGB555 words; no transparent holes; isolated VRAM rectangle 768,320 32×64')
h=a.old_harness.read_text();q=a.new_harness.read_text()
start=' if(argc>4&&!strcmp(argv[4],"escortpillar")){';end=' if(argc>4&&!strcmp(argv[4],"menuatlas")){'
assert q.count(start)==1 and q[:q.index(start)]==h[:h.index(end)] and q[q.index(end):]==h[h.index(end):]
print('PASS harness changes only add optional real controller capture, normal 240 test route exact')
for base,original,off in [(a.source_baseline,s,a.old_off.parent/'src'),(a.source_current,n,a.new_off.parent/'src')]:
 b=files(base);m=files(off)
 assert set(b)==set(m) and {k for k in b if b[k]!=m[k]}=={'escort_scene.h'}
 f='static void escort_column(int x,int z,int base,int height,int r){'
 assert (off/'escort_scene.h').read_text()==original.replace(f,f+'\n return; /* diagnostic: suppress only this column draw */')
print('PASS actual independent column-off diagnostics suppress only the same column function')
def rgb(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def bmask(a):
 r,g,b=a.transpose(2,0,1);return (b>g*1.25)&(g>r*1.25)&(b>20)
def quant(a,m):return np.percentile(a[m],[10,25,50,75,90],axis=0)
refs=[]
for name,box in [('C1331',(190,68,335,205)),('C1332',(190,85,345,225)),('C1333',(190,65,345,215))]:
 x0,y0,x1,y1=box;im=rgb(a.source_frames/(name+'.png'))[y0:y1,x0:x1];refs.append(im[bmask(im)])
ref=np.concatenate(refs);sq=np.percentile(ref,[10,25,50,75,90],axis=0)
hold=rgb(a.source_frames/'C1334.png')[235:320,350:450];hold=quant(hold,bmask(hold))
assert sq.astype(int).tolist()==[[0,10,32],[2,16,48],[6,28,75],[16,46,104],[25,65,127]]
assert hold.astype(int).tolist()==[[0,12,37],[3,22,58],[9,35,86],[18,55,116],[28,75,139]]
print('SOURCE C1331/1332/1333 blue flutes with dark horizontal collars; independent C1334 holdout; local palette comparison not original texture recovery')
def trace(d):return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith('ESCORTPILLAR ')]
def bench(d):return next(l for l in (d/'trace.log').read_text().splitlines() if l.startswith('PASS ESCORTPILLAR 600'))
for fmt in ['exe','cue']:
 roots=(a.baseline,a.capture_root,a.old_off,a.new_off);dirs=[p/f'escortpillar-{fmt}' for p in roots];b,c,oo,no=dirs
 rows=[trace(d) for d in dirs]
 assert len(rows[0])==22 and rows[2]==rows[3]
 assert [x.rsplit(" polys ",1)[0] for x in rows[0]]==[x.rsplit(" polys ",1)[0] for x in rows[1]]
 deltas={x.split()[1]:int(y.rsplit(" polys ",1)[1])-int(x.rsplit(" polys ",1)[1]) for x,y in zip(rows[0],rows[1]) if x!=y}
 assert deltas=={"base":3,"tier1":3,"tier2":2,"tier3":3,"ledge":3},deltas
 # Diagnostic polygon counts may differ; remove only packet count.
 assert [x.rsplit(' polys ',1)[0] for x in rows[0]]==[x.rsplit(' polys ',1)[0] for x in rows[2]]
 assert bench(b)==bench(c)=='PASS ESCORTPILLAR 600 VBlanks updates 100 max polygons 2101 overflow 0'
 assert bench(oo)==bench(no)=='PASS ESCORTPILLAR 600 VBlanks updates 120 max polygons 1541 overflow 0'
 total=0;changed=0
 fs=sorted(b.glob('*.ppm'));assert len(fs)==22
 for f in fs:
  x,y,h,k=[rgb(d/f.name) for d in dirs]
  assert np.array_equal(h,k)
  diff=(x!=y).any(2);u=(x!=h).any(2)|(y!=k).any(2)
  assert not (diff&~u).any()
  total+=int(diff.sum());changed+=int(diff.any())
  for d,im in zip(roots,(x,y,h,k)):
   assert np.array_equal(im,rgb(d/f'escortpillar-{"cue" if fmt=="exe" else "exe"}'/f.name))
 assert total==288460 and changed==22
 print(f'PASS {fmt}: 22 matched controller views, all 288,460 changed pixels within actual column support; actor-off backgrounds exact; gameplay exact; five near-column views add 2–3 packets, other 17 packet counts exact')
 primary=[];held=[]
 for name,want in [('base',(114,36,123,95)),('tier1',(114,36,123,95)),('tier2',(122,36,131,95)),('tier3',(114,36,123,95)),('ledge',(100,49,125,134))]:
  f=f'escortpillar-{name}.ppm';x,y=rgb(b/f),rgb(c/f);h,k=rgb(oo/f),rgb(no/f)
  p0=quant(x,(x!=h).any(2)&bmask(x));p1=quant(y,(y!=k).any(2)&bmask(y))
  vals=(int(abs(p0-sq).sum()),int(abs(p1-sq).sum()),int(abs(p0-hold).sum()),int(abs(p1-hold).sum()))
  assert vals==want,(name,vals)
  primary.append(vals[:2]);held.append(vals[2:])
  print(f'PASS {fmt} {name}: local palette quantile errors {vals[0]} -> {vals[1]}, independent holdout {vals[2]} -> {vals[3]}')
 assert np.sum(primary,axis=0).tolist()==[564,193] and np.sum(held,axis=0).tolist()==[625,514]
 print(f'PASS {fmt}: primary palette distance 564 -> 193 across five views; independent holdout 625 -> 514 in aggregate (four improve, ledge worsens 125 -> 134). No global accuracy percentage.')
 print(f'PASS {fmt}: dedicated 100/600 VBlank updates, max polygons 2101, zero overflow exact')
if not a.skip_full:
 for fmt in ['exe','cue']:
  log=(a.capture_root/f'test-{fmt}.log').read_text()
  assert sum(l.startswith('PASS') for l in log.splitlines())==240
  for phrase in ('PASS C witch 600 VBlanks, updates 300 max polygons 1287 overflow 0','PASS C pond 600 VBlanks, updates 300 max polygons 934 overflow 0','PASS C daylight 600 VBlanks updates 150 max polygons 1437 overflow 0','PASS C pale winged form flutters near Alice during movement','PASS C first bright winged encounter and red reaction, HUD stays 5/5','PASS C second encounter produces observed 5/5 to 4/5 change','PASS C selector replay restores escort opening and all local state'):
   assert phrase in log,phrase
  print(f'PASS {fmt}: 240 controls and earlier budgets retained')
if a.baseline_full:
 # Native full-suite outputs shared with prior verified release. Exclude
 # Area 13 where columns are expected to change; preserve unrelated replay.
 paths=sorted(x for x in a.capture_root.glob('*.ppm') if not x.name.startswith('escort-') and (a.baseline_full/x.name).is_file())
 assert len(paths)>100
 diff=[x.name for x in paths if x.read_bytes()!=(a.baseline_full/x.name).read_bytes()]
 assert not diff,diff
 print(f'PASS {len(paths)} matching full-suite non-Area13 capture files byte-identical across old/new build')

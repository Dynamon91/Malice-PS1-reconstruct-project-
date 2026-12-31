"""Old/new native opening root material isolation and color comparisons."""
from pathlib import Path
import argparse,hashlib,re,subprocess,tempfile,shutil
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ['baseline','old_off','new_off']:p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v084/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,default=Path('release/v085/root-prep/original-psx_harness.c'))
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--source-frames',type=Path,default=Path('build/v081-area13-ref'))
p.add_argument('--old-makefile',type=Path,default=Path('release/v085/root-prep/original-Makefile'))
p.add_argument('--new-makefile',type=Path,default=Path('Makefile'))
p.add_argument('--generator',type=Path,default=Path('tools/make_escort_root.py'))
p.add_argument('--packer',type=Path,default=Path('tools/pack_texture.py'))
p.add_argument('--baseline-full',type=Path)
p.add_argument('--skip-full',action='store_true')
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(new)-set(old)=={'escort_root_texture.h'} and set(old)<=set(new) and {k for k in old if old[k]!=new[k]}=={'escort_scene.h'}
s=(a.source_baseline/'escort_scene.h').read_text();n=(a.source_current/'escort_scene.h').read_text()
o=s.replace('#include "escort_pillar_texture.h"','#include "escort_pillar_texture.h"\n#include "escort_root_texture.h"')
o=o.replace(' RECT g={896,256,64,64};',' RECT root={800,320,96,64};dialog_upload(&root,(PackedTexture)PACKED_TEXTURE(escort_root_rle));\n RECT g={896,256,64,64};',1)
o=o.replace('escort_quad(r[j][i],r[j][k],r[j+1][i],r[j+1][k],i>=3&&i<=6?3:1);','int u0=i==2?64:i==7?95:(i>=3&&i<=6?96:32),u1=i==7?64:u0+31;f_texquad(r[j][i],r[j][k],r[j+1][i],r[j+1][k],u0,j&1?127:64,u1,j&1?64:127);',1)
assert o==n
print('PASS only isolated opening root atlas upload and UV changes; geometry, all other textures, actors, paths, collision and distinct threshold exact')
assert a.new_makefile.read_text()==a.old_makefile.read_text().replace('src/escort_pillar_texture.h\n','src/escort_pillar_texture.h src/escort_root_texture.h\n')
print('PASS explicit new atlas dependency retained in Makefile')
with tempfile.TemporaryDirectory() as d:
 d=Path(d);(d/'src').mkdir();(d/'build').mkdir()
 shutil.copy(a.generator,d/'make_escort_root.py');shutil.copy(a.packer,d/'pack_texture.py')
 subprocess.run(['python',str(d/'make_escort_root.py')],cwd=d,check=True)
 assert (d/'src/escort_root_texture.h').read_bytes()==(a.source_current/'escort_root_texture.h').read_bytes()
words=[int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',(a.source_current/'escort_root_texture.h').read_text())];decoded=[];i=0
while i<len(words):
 code=words[i];i+=1;k=code&0x7fff;assert k
 if code&0x8000:decoded.extend([words[i]]*k);i+=1
 else:decoded.extend(words[i:i+k]);i+=k
assert len(decoded)==6144 and all(0<x<0x8000 for x in decoded)
print('PASS independently reproducible 6,144 opaque RGB555 words; no transparent holes; isolated 96×64 VRAM at (800,320), no overlap with pillar rectangle')
h=a.old_harness.read_text();q=a.new_harness.read_text();start=' if(argc>4&&!strcmp(argv[4],"escortroot")){';end=' if(argc>4&&!strcmp(argv[4],"menuatlas")){'
assert q.count(start)==1 and q[:q.index(start)]==h[:h.index(end)] and q[q.index(end):]==h[h.index(end):]
print('PASS optional controller capture only; former 240 route statements exact')
for base,original,off in [(a.source_baseline,s,a.old_off.parent/'src'),(a.source_current,n,a.new_off.parent/'src')]:
 b=files(base);m=files(off)
 assert set(b)==set(m) and {k for k in b if b[k]!=m[k]}=={'escort_scene.h'}
 f='static void escort_root(void){'
 assert (off/'escort_scene.h').read_text()==original.replace(f,f+'\n return; /* diagnostic: suppress only opening curved root */')
print('PASS independent old/new actual root-off diagnostic source deltas')
def rgb(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def tmask(a):
 r,g,b=a.transpose(2,0,1);return (g>r*1.6)&(b>r*1.5)&(b>30)&(g>30)&(b>g*.7)
def mmask(a):
 r,g,b=a.transpose(2,0,1);return (g>r*1.8)&(g>b*1.5)&(g>30)
def quant(a,m):return np.percentile(a[m],[10,25,50,75,90],axis=0)
refs=[]
for name,box in [('C1308',(270,100,560,265)),('C1311',(400,65,620,245))]:
 x0,y0,x1,y1=box;im=rgb(a.source_frames/(name+'.png'))[y0:y1,x0:x1];refs.append(im[tmask(im)])
sq=np.percentile(np.concatenate(refs),[10,25,50,75,90],axis=0)
hold=rgb(a.source_frames/'C1313.png')[90:270,200:600];hold=quant(hold,tmask(hold))
moss=rgb(a.source_frames/'C1324.png')[80:280,100:265];moss=quant(moss,mmask(moss))
assert sq.astype(int).tolist()==[[0,35,37],[0,40,42],[1,46,48],[3,54,55],[5,61,61]]
assert hold.astype(int).tolist()==[[1,60,48],[2,65,53],[3,69,61],[4,72,70],[5,75,74]]
assert moss.astype(int).tolist()==[[0,46,0],[0,56,1],[0,76,3],[1,91,5],[2,108,9]]
print('SOURCE C1308/1311 teal matte bark, irregular fringe; brighter close C1313 and bright upper moss C1324; local comparison only')
def trace(d):return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith('ESCORTROOT ')]
def bench(d,arch=False):return next(l for l in (d/'trace.log').read_text().splitlines() if l.startswith('PASS ESCORTROOT '+('ARCH ' if arch else '')+'600'))
expected={'approach-2':((477,303,164),(137,97,92)),'approach-5':((477,303,164),(137,97,100)),'close':((558,384,0),(161,83,0)),'entry':((477,303,164),(137,97,92)),'orbit-0':((469,295,164),(121,103,100)),'orbit-3':((231,101,172),(38,202,150)),'orbit-4':((257,127,164),(34,186,150)),'orbit-6':((469,295,164),(121,103,100))}
for fmt in ['exe','cue']:
 roots=(a.baseline,a.capture_root,a.old_off,a.new_off);dirs=[p/f'escortroot-{fmt}' for p in roots];b,c,oo,no=dirs
 rows=[trace(d) for d in dirs]
 assert len(rows[0])==16 and rows[2]==rows[3]
 unzip=lambda r:[x.rsplit(' polys ',1)[0] for x in r]
 assert unzip(rows[0])==unzip(rows[1]) and unzip(rows[0][:-1])==unzip(rows[2][:-1])
 deltas={x.split()[1]:int(y.rsplit(' polys ',1)[1])-int(x.rsplit(' polys ',1)[1]) for x,y in zip(rows[0],rows[1]) if x!=y}
 assert deltas=={'entry':1,'approach-1':1,'approach-2':1,'approach-5':1,'orbit-7':1}
 assert bench(b,True)==bench(c,True)=='PASS ESCORTROOT ARCH 600 VBlanks updates 120 max polygons 1671 overflow 0'
 assert bench(oo,True)==bench(no,True)=='PASS ESCORTROOT ARCH 600 VBlanks updates 150 max polygons 1569 overflow 0'
 assert all(bench(d)=='PASS ESCORTROOT 600 VBlanks updates 150 max polygons 1488 overflow 0' for d in dirs)
 total=changed=0;valslist=[]
 fs=sorted(b.glob('*.ppm'));assert len(fs)==16
 for f in fs:
  x,y,h,k=[rgb(d/f.name) for d in dirs];assert np.array_equal(h,k)
  diff=(x!=y).any(2);u=(x!=h).any(2)|(y!=k).any(2)
  assert not (diff&~u).any()
  total+=int(diff.sum());changed+=int(diff.any())
  for d,im in zip(roots,(x,y,h,k)):
   assert np.array_equal(im,rgb(d/f'escortroot-{"cue" if fmt=="exe" else "exe"}'/f.name))
  name=f.stem.split('escortroot-')[1]
  if name in expected:
   z=[]
   for im,off in [(x,h),(y,k)]:
    mask=(im!=off).any(2);q=quant(im,mask&tmask(im));mm=mask&mmask(im)
    z.append((int(abs(q-sq).sum()),int(abs(q-hold).sum()),int(abs(quant(im,mm)-moss).sum()) if mm.sum() else 0))
   assert tuple(z)==expected[name],(name,z)
   valslist.append(z)
   print(f'PASS {fmt} {name}: local teal error {z[0][0]} -> {z[1][0]}, brighter close reference {z[0][1]} -> {z[1][1]}, moss {z[0][2]} -> {z[1][2]}')
 assert total==421943 and changed==15
 assert np.sum(valslist,axis=0).tolist()==[[3415,2111,1156],[886,968,784]]
 assert (b/'escortroot-pillar.ppm').read_bytes()==(c/'escortroot-pillar.ppm').read_bytes()
 print(f'PASS {fmt}: 16 matched controller views, 15 changed, pillar after arch pixel-identical; 421,943 changed pixels within actual root support, root-off backgrounds exact; gameplay exact, five views add one packet')
 print(f'PASS {fmt}: local teal palette error 3415 -> 886; brighter close reference 2111 -> 968 (six improve, two dark orbits worsen); visible moss 1156 -> 784. Not whole-game accuracy.')
 print(f'PASS {fmt}: arch active 120/600 VBlank updates max1671, later 150/600 max1488; zero overflow exact')
if not a.skip_full:
 for fmt in ['exe','cue']:
  log=(a.capture_root/f'test-{fmt}.log').read_text()
  assert sum(l.startswith('PASS') for l in log.splitlines())==240
  for phrase in ('PASS C witch 600 VBlanks, updates 300 max polygons 1287 overflow 0','PASS C pond 600 VBlanks, updates 300 max polygons 934 overflow 0','PASS C daylight 600 VBlanks updates 150 max polygons 1437 overflow 0','PASS C traversable curved turquoise root','PASS C carved pillar approached, raised step collision','PASS C raised stone threshold reached, no inferred nest delivery','PASS C second encounter produces observed 5/5 to 4/5 change','PASS C selector replay restores escort opening and all local state'):
   assert phrase in log,phrase
  print(f'PASS {fmt}: 240 controls and prior budgets retained')
if a.baseline_full:
 paths=sorted(x for x in a.capture_root.glob('*.ppm') if not x.name.startswith('escort-') and (a.baseline_full/x.name).is_file())
 assert len(paths)>100
 diff=[x.name for x in paths if x.read_bytes()!=(a.baseline_full/x.name).read_bytes()]
 assert not diff,diff
 print(f'PASS {len(paths)} matching full-suite non-Area13 capture files byte-identical across old/new build')

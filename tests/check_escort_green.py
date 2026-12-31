"""Actual native late green material isolation and preserved packet stress."""
from pathlib import Path
import argparse,hashlib,re,subprocess,tempfile,shutil
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','old_off','new_off'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v087/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,default=Path('release/v088/green-prep/original-psx_harness.c'))
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--source-frames',type=Path,default=Path('build/v088-green-ref'))
p.add_argument('--generator',type=Path,default=Path('tools/make_escort_green.py'))
p.add_argument('--packer',type=Path,default=Path('tools/pack_texture.py'))
p.add_argument('--packet-baseline',type=Path,default=Path('release/v087/stone-prep/candidate/build'))
p.add_argument('--baseline-full',type=Path)
p.add_argument('--skip-full',action='store_true')
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(old)==set(new) and {k for k in old if old[k]!=new[k]}=={'escort_green_textures.h'}
print('PASS only the existing late green RGB555 material changes; all native code, geometry, collision, light modulation, actors and other materials exact')
with tempfile.TemporaryDirectory() as d:
 d=Path(d);(d/'src').mkdir();(d/'build').mkdir()
 shutil.copy(a.generator,d/'make_escort_green.py');shutil.copy(a.packer,d/'pack_texture.py')
 subprocess.run(['python',str(d/'make_escort_green.py')],cwd=d,check=True)
 assert (d/'src/escort_green_textures.h').read_bytes()==(a.source_current/'escort_green_textures.h').read_bytes()
words=[int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',(a.source_current/'escort_green_textures.h').read_text())];decoded=[];i=0
while i<len(words):
 code=words[i];i+=1;k=code&0x7fff;assert k
 if code&0x8000:decoded.extend([words[i]]*k);i+=1
 else:decoded.extend(words[i:i+k]);i+=k
assert len(decoded)==4096 and all(0<x<0x8000 for x in decoded)
print('PASS independently reproducible 4,096 opaque RGB555 words; no transparent holes; unchanged 64×64 VRAM at (896,256)')
h=a.old_harness.read_text();q=a.new_harness.read_text();start=' if(argc>4&&!strcmp(argv[4],"escortgreen")){';end=' if(argc>4&&!strcmp(argv[4],"menuatlas")){'
assert q.count(start)==1 and q[:q.index(start)]==h[:h.index(end)] and q[q.index(end):]==h[h.index(end):]
print('PASS optional controller capture only; former 240 and packet route statements exact')
for base,off in [(a.source_baseline,a.old_off.parent/'src'),(a.source_current,a.new_off.parent/'src')]:
 b=files(base);m=files(off);assert set(b)==set(m) and {k for k in b if b[k]!=m[k]}=={'escort_scene.h'}
 s=(base/'escort_scene.h').read_text();f='static void escort_glowtri(Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2){'
 assert (off/'escort_scene.h').read_text()==s.replace(f,f+'\n return; /* diagnostic: suppress only late green top surface */')
print('PASS actual independent old/new diagnostics suppress only green top surface')
def rgb(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def mask(a):
 r,g,b=a.transpose(2,0,1);return (g>r*1.6)&(g>b*1.5)&(g>12)
def qu(a,k):return np.percentile(a[k],[10,25,50,75,90],axis=0)
refs={};alls=[]
for name,box in [('C1407',(110,190,420,345)),('C1420',(110,190,530,350)),('C1440',(110,180,530,350)),('C1450',(110,190,530,350)),('C1410',(170,180,460,340)),('C1425',(110,190,530,350)),('C1460',(110,190,530,350))]:
 x0,y0,x1,y1=box;im=rgb(a.source_frames/(name+'.png'))[y0:y1,x0:x1];refs[name]=qu(im,mask(im));alls.append(im[mask(im)])
src=np.concatenate(alls);sr=np.percentile(src,[10,25,50,75,90],axis=0)
assert sr.astype(int).tolist()==[[0,22,0],[0,37,0],[1,61,0],[4,94,3],[12,124,8]]
assert int((src[:,1]>=240).sum())==59
print('SOURCE later C1407/C1420/C1440/C1450/C1410/C1425/C1460 broad leaf patterns and variable light; aggregate and approximate motif comparisons only, not exact original positions')
def trace(d):return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith('ESCORTGREEN ')]
def bench(d):return next(l for l in (d/'trace.log').read_text().splitlines() if l.startswith('PASS ESCORTGREEN 600'))
tests=[('entry','C1407',(573,141)),('entry-close','C1407',(710,195)),('gold','C1420',(264,220)),('stem','C1425',(704,278)),('lower','C1410',(582,217)),('upper','C1420',(207,300)),('leaf','C1440',(412,72)),('leaf-close','C1440',(614,92)),('final-lower','C1450',(511,135)),('final-flowers','C1450',(246,30)),('final-stem','C1460',(731,228))]
for fmt in ('exe','cue'):
 roots=(a.baseline,a.capture_root,a.old_off,a.new_off);dirs=[p/f'escortgreen-{fmt}' for p in roots];b,c,oo,no=dirs
 rows=[trace(d) for d in dirs];assert len(rows[0])==20 and rows[0]==rows[1] and rows[2]==rows[3]
 state=lambda rows:[s.rsplit(' polys ',1)[0] for s in rows]
 assert state(rows[0])==state(rows[2])
 assert bench(b)==bench(c)=='PASS ESCORTGREEN 600 VBlanks updates 100 max polygons 1228 overflow 0'
 assert bench(oo)==bench(no)=='PASS ESCORTGREEN 600 VBlanks updates 120 max polygons 1106 overflow 0'
 total=0;fs=sorted(b.glob('*.ppm'));assert len(fs)==20
 valsall=[[],[]]
 for f in fs:
  x,y,h,k=[rgb(d/f.name) for d in dirs];assert np.array_equal(h,k)
  diff=(x!=y).any(2);u=(x!=h).any(2)|(y!=k).any(2);assert not (diff&~u).any() and diff.any()
  total+=int(diff.sum())
  for i,(im,off) in enumerate(((x,h),(y,k))):valsall[i].append(im[(im!=off).any(2)&mask(im)])
  for d,im in zip(roots,(x,y,h,k)):assert np.array_equal(im,rgb(d/f'escortgreen-{"cue" if fmt=="exe" else "exe"}'/f.name))
 assert total==390878
 agg=[]
 for vv in valsall:
  v=np.concatenate(vv);agg.append((len(v),int(abs(np.percentile(v,[10,25,50,75,90],axis=0)-sr).sum()),int((v[:,1]>=240).sum())))
 assert agg==[(393553,480,37718),(389443,68,0)]
 print(f'PASS {fmt}: 20 matched views, all 390,878 changed pixels within actual green floor support; old/new-off backgrounds exact, state and sampled packet counts exact')
 print(f'PASS {fmt}: aggregate source-local green palette distance 480 ->68; green-channel saturated selected pixels 37,718 ->0 (threshold >=240). Not overall accuracy.')
 vv=[]
 for tag,ref,want in tests:
  f=f'escortgreen-{tag}.ppm';x,y,h,k=[rgb(d/f) for d in dirs];z=[]
  for im,off in [(x,h),(y,k)]:z.append(int(abs(qu(im,(im!=off).any(2)&mask(im))-refs[ref]).sum()))
  assert tuple(z)==want;vv.append(z)
 assert np.sum(vv,axis=0).tolist()==[5554,1908]
 print(f'PASS {fmt}: approximate motif color comparisons 5554 ->1908 aggregate, ten of eleven improve; bright upper comparison worsens 207 ->300. 100/600 VBlank max1228 unchanged.')
if not a.skip_full:
 for fmt in ('exe','cue'):
  log=(a.capture_root/f'test-{fmt}.log').read_text()
  assert sum(l.startswith('PASS') for l in log.splitlines())==240
  for phrase in ('PASS C witch 600 VBlanks, updates 300 max polygons 1287 overflow 0','PASS C pond 600 VBlanks, updates 300 max polygons 934 overflow 0','PASS C daylight 600 VBlanks updates 150 max polygons 1437 overflow 0','PASS C brighter mossy clearing reached, 4/5 unchanged','PASS C last local lower passage reached at unchanged 4/5','PASS C local final boundary retains control and HP, no quest-success trigger'):
   assert phrase in log,phrase
  d=a.capture_root/f'escortpacket-{fmt}';b=a.packet_baseline/f'escortpacket-{fmt}'
  lines=lambda p,tag:[l.split() for l in (p/'trace.log').read_text().splitlines() if l.startswith(tag)]
  old=lines(b,'PACKET ');new=lines(d,'PACKET ');assert len(old)==len(new)==2816 and [r[:7] for r in old]==[r[:7] for r in new]
  assert all(int(r[-1])==0 for r in new) and lines(d,'PACKETTOTAL ')==[['PACKETTOTAL','overflow','0','cap','114688']]
  r=rgb(b/'escortpacket-interior-center-008.ppm')[11:43,18:82];rr,gg,bb=r.transpose(2,0,1);m=((rr>100)&(rr>gg*1.6)&(rr>bb*1.8))|((rr>100)&(gg>100)&(bb>110));assert int(m.sum())==615
  fs=sorted(d.glob('*.ppm'));assert len(fs)==352
  for f in fs:assert ((rgb(f)[11:43,18:82]==r).all(2)&m).sum()==615
  print(f'PASS {fmt}: full 240 controls, all 2816 camera-stress frames zero drop, peak {max(int(r[8]) for r in new)} of114688 bytes, all 352 HUD masks exact')
if a.baseline_full:
 paths=sorted(x for x in a.capture_root.glob('*.ppm') if not x.name.startswith('escort-') and (a.baseline_full/x.name).is_file());assert len(paths)>100
 diff=[x.name for x in paths if x.read_bytes()!=(a.baseline_full/x.name).read_bytes()];assert not diff,diff
 print(f'PASS {len(paths)} matching full-suite non-Area13 capture files byte-identical across old/new build')

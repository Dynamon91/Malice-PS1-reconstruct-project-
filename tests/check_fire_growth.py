"""Actual native C1181/C1192 rounded violet growth and existing support."""
from pathlib import Path
import argparse,hashlib,re,subprocess,tempfile,shutil
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','old_off','new_off'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v104/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,default=Path('release/v104/fire-ring-prep/refined/tests/psx_harness.c'))
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--generators',type=Path,default=Path('tools'))
p.add_argument('--packet-baseline',type=Path,default=Path('release/v104/fire-ring-prep/refined/build'))
p.add_argument('--source-frames',type=Path,default=Path('build/v102-fire-ref'))
p.add_argument('--baseline-full',type=Path)
p.add_argument('--skip-full',action='store_true')
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(new)==set(old) and {k for k in old if old[k]!=new[k]}=={'fire_scene.h','fire_textures.h'}
s=(a.source_baseline/'fire_scene.h').read_text();n=(a.source_current/'fire_scene.h').read_text()
i=s.index('static void fire_growth(');j=s.index('static void fire_hanging(',i);k=n.index('// Local violet rounded growth,');l=n.index('static void fire_hanging(',k)
assert s[:i]==n[:k] and s[j:]==n[l:]
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
print('PASS only growth visual mesh changes, original contact/health/route and harness exact')
def rle(p,name,n):
 s=p.read_text();start=s.index(name);part=s[start:s.index('};',start)]
 v=[int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',part)]
 out=[];i=0
 while i<len(v):
  tag=v[i];i+=1;k=tag&0x7fff;assert k>0
  if tag&0x8000:out.extend([v[i]]*k);i+=1
  else:out.extend(v[i:i+k]);i+=k
 assert len(out)==n
 return np.array(out,dtype=np.uint16)
o=rle(a.source_baseline/'fire_textures.h','fire_atlas_rle',8192).reshape(64,128);v=rle(a.source_current/'fire_textures.h','fire_atlas_rle',8192).reshape(64,128)
assert np.array_equal(o[:,:64],v[:,:64]) and np.array_equal(o[:,96:],v[:,96:]) and np.all(v[:,64:96]>0) and np.all(v[:,64:96]<0x8000)
assert np.array_equal(rle(a.source_baseline/'fire_textures.h','fire_rings_rle',4096),rle(a.source_current/'fire_textures.h','fire_rings_rle',4096))
print('PASS only violet growth/wedge tile words differ, corridor and ring texture words exact')
# Explicit top-corner coverage for existing rectangular collision.
for sx,sz in ((95,80),(105,140),(120,120)):
 dx=[115,100,0,-100,-115,-100,0,100];dz=[0,100,115,100,0,-100,-115,-100]
 poly=[(sx*x//100,sz*z//100) for x,z in zip(dx,dz)]
 for q in ((sx,sz),(-sx,sz),(-sx,-sz),(sx,-sz)):assert q in poly
assert 'static const short dx[]={115,100,0,-100,-115,-100,0,100},dz[]={0,100,115,100,0,-100,-115,-100};' in n
print('PASS all four corners of each of the three preexisting raised collision rectangles are included in the visual top polygon')
with tempfile.TemporaryDirectory() as d:
 d=Path(d);(d/'src').mkdir()
 for name in ('make_fire_atlas.py','pack_texture.py'):shutil.copy(a.generators/name,d/name)
 subprocess.run(['python',str(d/'make_fire_atlas.py')],cwd=d,check=True)
 assert (d/'src/fire_textures.h').read_bytes()==(a.source_current/'fire_textures.h').read_bytes()
print('PASS reproducible independent RGB555 purple growth atlas')
for base,off in [(a.source_baseline,a.old_off.parent/'src'),(a.source_current,a.new_off.parent/'src')]:
 b=files(base);m=files(off);assert set(b)==set(m) and {k for k in b if b[k]!=m[k]}=={'fire_scene.h'}
 s=(base/'fire_scene.h').read_text();f='static void fire_growth(int x,int z,int h,int rx,int rz){'
 s=s.replace(f,f+'\n return; /* diagnostic: suppress growth surfaces only */')
 s=s.replace('if(coarse_visible(-200,3200,230))','if(0 /* diagnostic: suppress shared violet wedge */)')
 assert (off/'fire_scene.h').read_text()==s
print('PASS independent old/new growth and shared-wedge-off source deltas')
def rgb(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def lines(p,tag):return [l.split() for l in (p/'trace.log').read_text().splitlines() if l.startswith(tag)]
def hud(ref,expected):
 r=rgb(ref)[11:43,18:82];rr,gg,bb=r.transpose(2,0,1);m=((rr>100)&(rr>gg*1.6)&(rr>bb*1.8))|((rr>100)&(gg>100)&(bb>110));assert int(m.sum())==expected
 return r,m
q=[10,25,50,75,90];source=rgb(a.source_frames/'C1181.png')[169:280,415:540]
tar=np.percentile(source.reshape(-1,3),q,axis=0).round().astype(int)
print('SOURCE selected C1181 purple growth crop; local palette only, different perspective',tar.tolist())
for fmt in ('exe','cue'):
 roots=(a.baseline,a.capture_root,a.old_off,a.new_off);dirs=[d/f'firecorridor-{fmt}' for d in roots];b,c,o,n=dirs
 rows=[[l.rsplit(' polys ',1)[0] for l in (d/'trace.log').read_text().splitlines() if l.startswith('FIRECORRIDOR ')] for d in dirs]
 assert all(q==rows[0] for q in rows) and len(rows[0])==58
 bench=lines(c,'FIREBENCH ');assert len(bench)==3 and all(q[5]=='100' and q[-1]=='0' for q in bench)
 print(f'PASS {fmt}: all three 100/600 VBlank benchmarks retained')
 total=changed=0;scores=[]
 fs=sorted(b.glob('*.ppm'));assert len(fs)==58
 for f in fs:
  x,y,h,k=[rgb(d/f.name) for d in dirs];assert np.array_equal(h,k),f
  dif=(x!=y).any(2);u=(x!=h).any(2)|(y!=k).any(2);assert not (dif&~u).any(),f
  total+=int(dif.sum());changed+=int(dif.any())
  for root,im in zip(roots,(x,y,h,k)):assert np.array_equal(im,rgb(root/f'firecorridor-{"cue" if fmt=="exe" else "exe"}'/f.name)),(root,f)
  if f.stem in ('firecorridor-rings','firecorridor-room','firecorridor-shelf','firecorridor-late-health3','firecorridor-late-zero'):
   ds=[int(np.abs(np.percentile(im[(im!=off).any(2)],q,axis=0).round().astype(int)-tar).sum()) for im,off in ((x,h),(y,k))]
   assert ds[1]<ds[0];scores.append(ds)
   print(f'PASS {fmt} {f.stem}: source-local palette distance {ds[0]} -> {ds[1]}')
 ss=np.array(scores)
 print(f'PASS {fmt}: 58 actual matched views, {changed} changed, all {total:,} changes confined to growth/wedge support; off backgrounds and states exact; selected aggregate palette {ss[:,0].sum()} -> {ss[:,1].sum()}, all5 improve')
 old=lines(b,'FIREPACKET ');new=lines(c,'FIREPACKET ');assert len(old)==len(new)==512 and [q[:6] for q in old]==[q[:6] for q in new] and all(int(q[-1])==0 for q in new)
 r5,m5=hud(a.packet_baseline/f'sandrock-{fmt}'/'sandrock-top.ppm',615);r4,m4=hud(a.packet_baseline/f'escortpacket-{fmt}'/'escortpacket-interior-center-008.ppm',615)
 for label,r,m in [('entry',r5,m5),('red',r4,m4)]:
  fs=sorted(c.glob(f'firecorridor-{label}-orbit-*.ppm'));assert len(fs)==16
  for f in fs:assert ((rgb(f)[11:43,18:82]==r).all(2)&m).sum()==615,f
 print(f'PASS {fmt}: 512 entry/red normal/close orbit updates, zero rejects peak {max(int(q[7]) for q in new)} of114688 and all32 HUD masks exact')
 d=a.capture_root/f'fireboundary-{fmt}';b=a.packet_baseline/f'fireboundary-{fmt}'
 state=lambda d:[l.rsplit(' polys ',1)[0] for l in (d/'trace.log').read_text().splitlines() if l.startswith('FIREBOUNDARY ')]
 assert state(d)==state(b) and len(state(d))==24
 r0,m0=hud(b/'fireboundary-late-support-close.ppm',626)
 for t,hp in [('early-edge',5),('early-edge-close',5),('late-support',0),('late-support-close',0),('late-edge',0),('narrow-block',0),('narrow-enter',0)]:
  r,m=(r5,m5) if hp==5 else (r0,m0);f=d/f'fireboundary-{t}.ppm'
  assert ((rgb(f)[11:43,18:82]==r).all(2)&m).sum()==m.sum(),f
 print(f'PASS {fmt}: prior 24 side-route states and seven held-out HUDs exact')
 if not a.skip_full:
  log=(a.capture_root/f'test-{fmt}.log').read_text();assert sum(l.startswith('PASS') for l in log.splitlines())==240
  for key in ('PASS C local replay of observed interior return retaining 1/5; skipped unverified exterior','PASS C observed 1/5 to 0/5 reaction after return, no invented ending'):assert key in log
  for mode,tag,nframes in [('sandrock','SANDROCKPACKET ',256),('sandplant','SANDPACKET ',256),('sandlight','SANDLIGHTPACKET ',256),('escortpacket','PACKET ',2816),('escortfirstpacket','PACKET ',256)]:
   d=a.capture_root/f'{mode}-{fmt}';b=a.packet_baseline/f'{mode}-{fmt}'
   old=lines(b,tag);new=lines(d,tag);assert len(old)==len(new)==nframes and old==new and all(int(q[-1])==0 for q in new)
   fs=sorted(d.glob('*.ppm'));assert all(f.read_bytes()==(b/f.name).read_bytes() for f in fs)
   print(f'PASS {fmt}: {mode} {nframes} exact counter updates, zero rejects, all {len(fs)} actual images byte-identical')
if a.baseline_full:
 paths=sorted(x for x in a.capture_root.glob('*.ppm') if not x.name.startswith('fire-') and (a.baseline_full/x.name).is_file());assert len(paths)>100
 diff=[x.name for x in paths if x.read_bytes()!=(a.baseline_full/x.name).read_bytes()];assert not diff,diff
 print(f'PASS {len(paths)} matching full-suite non-Area9 captures byte-identical across old/new build')

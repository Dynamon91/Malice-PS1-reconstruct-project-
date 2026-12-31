"""Actual native C1165–1287 yellow/maroon corridor and local red light proof."""
from pathlib import Path
import argparse,hashlib,re,subprocess,tempfile,shutil
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','old_off','new_off'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v101/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,default=Path('release/v101/sandwall-prep/organic/tests/psx_harness.c'))
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--old-makefile',type=Path,default=Path('release/v101/verify/Makefile'))
p.add_argument('--new-makefile',type=Path,default=Path('Makefile'))
p.add_argument('--generators',type=Path,default=Path('tools'))
p.add_argument('--packet-baseline',type=Path,default=Path('release/v101/sandwall-prep/organic/build'))
p.add_argument('--source-frames',type=Path,default=Path('build/v102-fire-ref'))
p.add_argument('--baseline-full',type=Path)
p.add_argument('--skip-full',action='store_true')
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(new)==set(old) and {k for k in old if old[k]!=new[k]}=={'fire_scene.h','fire_textures.h'}
s=(a.source_baseline/'fire_scene.h').read_text();n=(a.source_current/'fire_scene.h').read_text()
i=s.index('static unsigned fire_light(');j=s.index('static void fire_growth(',i);k=n.index('static unsigned fire_light(');l=n.index('static void fire_growth(',k)
assert s[:i]==n[:k]
# Lit triangle packet code exact; only colors and UVs change.
assert s[s.index('static void fire_gttri('):s.index('static void fire_litquad(')]==n[n.index('static void fire_gttri('):n.index('static void fire_litquad(')]
ss=s[j:];nn=n[l:];start=nn.index('// Independent uneven dark-track edge,');end=nn.index('static void fire_render(void)',start)
nn=nn[:start]+nn[end:]
a0=ss.index('  int edge=125+');a1=ss.index('  for(int i=0;i<4;i++)',a0)
b0=nn.index('  int x[5]={-w,-fire_strip');b1=nn.index('  for(int i=0;i<4;i++)',b0)
assert ss[:a0]==nn[:b0] and ss[a1:]==nn[b1:]
assert a.new_makefile.read_bytes()==a.old_makefile.read_bytes()
h=a.new_harness.read_text();i=h.index(' if(argc>4&&!strcmp(argv[4],"firecorridor"))');j=h.index(' if(argc>4&&!strcmp(argv[4],"menuatlas"))',i)
assert h[:i]+h[j:]==a.old_harness.read_text()
print('PASS only lit surface palette, light, UV and central material strip boundary change; world collision, outer endpoints, gameplay and all other scene code exact, optional route only')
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
assert np.array_equal(o[:,64:96],v[:,64:96]) and np.all(v>0) and np.all(v<0x8000)
assert np.array_equal(rle(a.source_baseline/'fire_textures.h','fire_rings_rle',4096),rle(a.source_current/'fire_textures.h','fire_rings_rle',4096))
print('PASS growth tile and ring atlas words exact; changed opaque warm/maroon/red surfaces only')
with tempfile.TemporaryDirectory() as d:
 d=Path(d);(d/'src').mkdir()
 for name in ('make_fire_atlas.py','pack_texture.py'):shutil.copy(a.generators/name,d/name)
 subprocess.run(['python',str(d/'make_fire_atlas.py')],cwd=d,check=True)
 assert (d/'src/fire_textures.h').read_bytes()==(a.source_current/'fire_textures.h').read_bytes()
print('PASS independently reproducible RGB555 RLE material atlas')
for base,off in [(a.source_baseline,a.old_off.parent/'src'),(a.source_current,a.new_off.parent/'src')]:
 b=files(base);m=files(off);assert set(b)==set(m) and {k for k in b if b[k]!=m[k]}=={'fire_scene.h'}
 s=(base/'fire_scene.h').read_text();f='static void fire_litquad(Pos a,Pos b,Pos c,Pos d,int mat,int wall){'
 assert (off/'fire_scene.h').read_text()==s.replace(f,f+'\n return; /* diagnostic: suppress lit corridor surfaces only */')
print('PASS independent old/new lit-surface-off source deltas')
def rgb(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def lines(p,tag):return [l.split() for l in (p/'trace.log').read_text().splitlines() if l.startswith(tag)]
def hud(ref):
 r=rgb(ref)[11:43,18:82];rr,gg,bb=r.transpose(2,0,1);m=((rr>100)&(rr>gg*1.6)&(rr>bb*1.8))|((rr>100)&(gg>100)&(bb>110));assert int(m.sum())==615
 return r,m
q=[10,25,50,75,90];source=rgb(a.source_frames/'C1165.png')
targets=[np.percentile(source[210:350,95:200].reshape(-1,3),q,axis=0).round().astype(int),np.percentile(source[110:190,270:390].reshape(-1,3),q,axis=0).round().astype(int)]
print('SOURCE selected C1165 lower yellow side and dark track, approximate different camera local palettes',*[x.tolist() for x in targets])
for fmt in ('exe','cue'):
 roots=(a.baseline,a.capture_root,a.old_off,a.new_off);dirs=[d/f'firecorridor-{fmt}' for d in roots];b,c,o,n=dirs
 rows=[[l.rsplit(' polys ',1)[0] for l in (d/'trace.log').read_text().splitlines() if l.startswith('FIRECORRIDOR ')] for d in dirs]
 assert all(q==rows[0] for q in rows) and len(rows[0])==58
 print('PASS aligned actual controller states and animation frames across baseline/current/off variants')
 bench=[lines(d,'FIREBENCH ') for d in dirs];assert bench[0]==bench[1] and len(bench[0])==3 and all(q[5]=='100' and q[-1]=='0' for q in bench[1])
 print('PASS',fmt,'actual benchmarks',bench[1])
 total=changed=0
 fs=sorted(b.glob('*.ppm'));assert len(fs)==58
 for f in fs:
  x,y,h,k=[rgb(d/f.name) for d in dirs];assert np.array_equal(h,k),f
  dif=(x!=y).any(2);u=(x!=h).any(2)|(y!=k).any(2);assert not (dif&~u).any(),f
  total+=int(dif.sum());changed+=int(dif.any())
  for root,im in zip(roots,(x,y,h,k)):assert np.array_equal(im,rgb(root/f'firecorridor-{"cue" if fmt=="exe" else "exe"}'/f.name)),(root,f)
  if f.stem=='firecorridor-entry':
   for j,sl in enumerate([(slice(170,230),slice(12,72)),(slice(190,235),slice(142,178))]):
    scores=[int(np.abs(np.percentile(im[sl].reshape(-1,3),q,axis=0).round().astype(int)-targets[j]).sum()) for im in (x,y)]
    assert scores[1]<scores[0];print(f'PASS {fmt}: selected native {"warm side" if j==0 else "dark track"} RGB quantile distance {scores[0]} -> {scores[1]}')
 print(f'PASS {fmt}: 58 actual matched views, {changed} changed, all {total:,} changes confined to lit surface support, off backgrounds and gameplay exact')
 old=lines(b,'FIREPACKET ');new=lines(c,'FIREPACKET ');assert len(old)==len(new)==512 and [q[:6] for q in old]==[q[:6] for q in new] and all(int(q[-1])==0 for q in new)
 r5,m5=hud(a.packet_baseline/f'sandrock-{fmt}'/'sandrock-top.ppm');r4,m4=hud(a.packet_baseline/f'escortpacket-{fmt}'/'escortpacket-interior-center-008.ppm')
 for label,r,m in [('entry',r5,m5),('red',r4,m4)]:
  fs=sorted(c.glob(f'firecorridor-{label}-orbit-*.ppm'));assert len(fs)==16
  for f in fs:assert ((rgb(f)[11:43,18:82]==r).all(2)&m).sum()==615,f
 print(f'PASS {fmt}: 512 entry/red normal/close orbit updates, zero rejects, peak {max(int(q[7]) for q in new)} of114688 and all32 HUD masks exact')
 if not a.skip_full:
  log=(a.capture_root/f'test-{fmt}.log').read_text();assert sum(l.startswith('PASS') for l in log.splitlines())==240
  for key in ('PASS C local replay of observed interior return retaining 1/5; skipped unverified exterior','PASS C observed 1/5 to 0/5 reaction after return, no invented ending'):assert key in log
  # Prior Area7 and Area13 camera routes remain exact (including their images).
  for mode,tag,count,nframes in [('sandrock','SANDROCKPACKET ',16,256),('sandplant','SANDPACKET ',16,256),('sandlight','SANDLIGHTPACKET ',16,256),('escortpacket','PACKET ',352,2816),('escortfirstpacket','PACKET ',32,256)]:
   d=a.capture_root/f'{mode}-{fmt}';b=a.packet_baseline/f'{mode}-{fmt}'
   old=lines(b,tag);new=lines(d,tag);assert len(old)==len(new)==nframes and old==new and all(int(q[-1])==0 for q in new)
   fs=sorted(d.glob('*.ppm'))
   assert all(f.read_bytes()==(b/f.name).read_bytes() for f in fs)
   print(f'PASS {fmt}: {mode} {nframes} exact counter updates, zero rejects, all {len(fs)} actual images byte-identical')
if a.baseline_full:
 paths=sorted(x for x in a.capture_root.glob('*.ppm') if not x.name.startswith('fire-') and (a.baseline_full/x.name).is_file());assert len(paths)>100
 diff=[x.name for x in paths if x.read_bytes()!=(a.baseline_full/x.name).read_bytes()];assert not diff,diff
 print(f'PASS {len(paths)} matching full-suite non-Area9 captures byte-identical across old/new build')

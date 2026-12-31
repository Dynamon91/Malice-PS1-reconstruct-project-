"""Actual native C1243 overhead violet cluster approximation and local stress checks."""
from pathlib import Path
import argparse,hashlib
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','old_off','new_off'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v106/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,default=Path('release/v106/fire-leaf-prep/curled/tests/psx_harness.c'))
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--packet-baseline',type=Path,default=Path('release/v106/fire-leaf-prep/curled/build'))
p.add_argument('--source-frames',type=Path,default=Path('build/v102-fire-ref'))
p.add_argument('--baseline-full',type=Path)
p.add_argument('--skip-full',action='store_true')
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(new)==set(old) and {k for k in old if old[k]!=new[k]}=={'fire_scene.h'}
s=(a.source_baseline/'fire_scene.h').read_text();n=(a.source_current/'fire_scene.h').read_text()
i=s.index('static void fire_overhead(');j=s.index('static void fire_final_shapes(',i);k=n.index('static void fire_overhead(');l=n.index('static void fire_final_shapes(',k)
assert s[:i]==n[:k]
old=s[j:];new=n[l:];start=old.index('  for(int i=0;i<5;i++){');end=old.index('  Pos a={-360',start)
start2=new.index('  fire_overhead(-166');end2=new.index('  Pos a={-360',start2)
assert old[:start]==new[:start2] and old[end:]==new[end2:]
h=a.new_harness.read_text();i=h.index(' if(argc>4&&!strcmp(argv[4],"fireoverhead"))');j=h.index(' if(argc>4&&!strcmp(argv[4],"menuatlas"))',i)
assert h[:i]+h[j:]==a.old_harness.read_text()
print('PASS only overhead cluster shape, scenic lobe placements and optional controller route change; gameplay, collision and textures exact')
for base,off in [(a.source_baseline,a.old_off.parent/'src'),(a.source_current,a.new_off.parent/'src')]:
 b=files(base);m=files(off);assert set(b)==set(m) and {k for k in b if b[k]!=m[k]}=={'fire_scene.h'}
 s=(base/'fire_scene.h').read_text();f='static void fire_overhead(int x,int y,int z,int r){'
 assert (off/'fire_scene.h').read_text()==s.replace(f,f+'\n return; /* diagnostic: suppress overhead violet cluster only */')
print('PASS independent old/new overhead-cluster-off sources')
def rgb(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def lines(p,tag):return [l.split() for l in (p/'trace.log').read_text().splitlines() if l.startswith(tag)]
def hud(ref,expected):
 r=rgb(ref)[11:43,18:82];rr,gg,bb=r.transpose(2,0,1);m=((rr>100)&(rr>gg*1.6)&(rr>bb*1.8))|((rr>100)&(gg>100)&(bb>110));assert int(m.sum())==expected
 return r,m
def violet(im):
 r,g,b=im.transpose(2,0,1);return (b>g*1.35)&(b>12)
q=[10,25,50,75,90];source=rgb(a.source_frames/'C1243.png')[52:151,220:460];m=violet(source)
tar=np.percentile(source[m],q,axis=0).round().astype(int)
print('SOURCE selected C1243 violet/blue cluster, local palette only, different perspective',tar.tolist())
for fmt in ('exe','cue'):
 roots=(a.baseline,a.capture_root,a.old_off,a.new_off);dirs=[d/f'fireoverhead-{fmt}' for d in roots];b,c,o,n=dirs
 rows=[[l.rsplit(' polys ',1)[0] for l in (d/'trace.log').read_text().splitlines() if l.startswith('FIREOVERHEAD ')] for d in dirs]
 assert all(q==rows[0] for q in rows) and len(rows[0])==38
 bench=lines(c,'FIREOVERHEADBENCH ');assert len(bench)==1 and bench[0][5]=='100' and bench[0][-1]=='0'
 print(f'PASS {fmt}: 100/600 VBlank actual overhead benchmark retained',lines(b,'FIREOVERHEADBENCH '),bench)
 total=changed=0;scores=[]
 fs=sorted(b.glob('*.ppm'));assert len(fs)==38
 for f in fs:
  x,y,h,k=[rgb(d/f.name) for d in dirs];assert np.array_equal(h,k),f
  dif=(x!=y).any(2);u=(x!=h).any(2)|(y!=k).any(2);assert not (dif&~u).any(),f
  total+=int(dif.sum());changed+=int(dif.any())
  for root,im in zip(roots,(x,y,h,k)):assert np.array_equal(im,rgb(root/f'fireoverhead-{"cue" if fmt=="exe" else "exe"}'/f.name)),(root,f)
  if f.stem in ('fireoverhead-center-entry','fireoverhead-cluster-near','fireoverhead-cluster-orbit-0-1','fireoverhead-cluster-orbit-0-3','fireoverhead-cluster-limit'):
   ds=[int(np.abs(np.percentile(im[(im!=off).any(2)&violet(im)],q,axis=0).round().astype(int)-tar).sum()) for im,off in ((x,h),(y,k))]
   assert ds[1]<ds[0];scores.append(ds)
   print(f'PASS {fmt} {f.stem}: source-local violet palette distance {ds[0]} -> {ds[1]}')
 ss=np.array(scores)
 print(f'PASS {fmt}: 38 actual matched views, {changed} changed, all {total:,} changes confined to cluster support; off backgrounds and states exact; selected aggregate palette {ss[:,0].sum()} -> {ss[:,1].sum()}, all5 improve')
 old=lines(b,'FIREOVERHEADPACKET ');new=lines(c,'FIREOVERHEADPACKET ');assert len(old)==len(new)==256 and [q[:6] for q in old]==[q[:6] for q in new] and all(int(q[-1])==0 for q in new)
 r0,m0=hud(a.packet_baseline/f'firecorridor-{fmt}'/'firecorridor-final-health1.ppm',604)
 fs=sorted(c.glob('fireoverhead-cluster-orbit-*.ppm'));assert len(fs)==16
 for f in fs:assert ((rgb(f)[11:43,18:82]==r0).all(2)&m0).sum()==604,f
 print(f'PASS {fmt}: 256 normal/close cluster orbit updates, zero rejects peak {max(int(q[7]) for q in new)} of114688 and all16 HUD masks exact')
 if not a.skip_full:
  log=(a.capture_root/f'test-{fmt}.log').read_text();assert sum(l.startswith('PASS') for l in log.splitlines())==240
  for key in ('PASS C local replay of observed interior return retaining 1/5; skipped unverified exterior','PASS C observed 1/5 to 0/5 reaction after return, no invented ending'):assert key in log
  # Previous actual Area9 routes remain at the same pace/state.
  for mode,tag,count in [('fireleaf','FIRELEAF',31),('fireboundary','FIREBOUNDARY',24),('firecorridor','FIRECORRIDOR',58)]:
   d=a.capture_root/f'{mode}-{fmt}';b=a.packet_baseline/f'{mode}-{fmt}'
   state=lambda q:[l.rsplit(' polys ',1)[0] for l in (q/'trace.log').read_text().splitlines() if l.startswith(tag+' ')]
   assert len(state(d))==count and state(d)==state(b)
   if mode=='firecorridor':
    bench=lines(d,'FIREBENCH ');assert len(bench)==3 and all(q[5]=='100' and q[-1]=='0' for q in bench)
    old=lines(b,'FIREPACKET ');new=lines(d,'FIREPACKET ');assert len(old)==len(new)==512 and [q[:6] for q in old]==[q[:6] for q in new] and all(int(q[-1])==0 for q in new)
    r5,m5=hud(a.packet_baseline/f'sandrock-{fmt}'/'sandrock-top.ppm',615);r4,m4=hud(a.packet_baseline/f'escortpacket-{fmt}'/'escortpacket-interior-center-008.ppm',615)
    for label,r,m in [('entry',r5,m5),('red',r4,m4)]:
     fs=sorted(d.glob(f'firecorridor-{label}-orbit-*.ppm'));assert len(fs)==16
     for f in fs:assert ((rgb(f)[11:43,18:82]==r).all(2)&m).sum()==615,f
    print(f'PASS {fmt}: earlier 512 fiery corridor orbit updates zero rejects and32 HUDs exact, same benchmarks')
   elif mode=='fireleaf':
    bench=lines(d,'FIRELEAFBENCH ');assert len(bench)==1 and bench[0][5]=='100' and bench[0][-1]=='0'
    old=lines(b,'FIRELEAFPACKET ');new=lines(d,'FIRELEAFPACKET ');assert len(old)==len(new)==256 and [q[:6] for q in old]==[q[:6] for q in new] and all(int(q[-1])==0 for q in new)
    r0,m0=hud(a.packet_baseline/f'fireboundary-{fmt}'/'fireboundary-late-support-close.ppm',626)
    fs=sorted(d.glob('fireleaf-leaf-orbit-*.ppm'));assert len(fs)==16
    for f in fs:assert ((rgb(f)[11:43,18:82]==r0).all(2)&m0).sum()==626,f
    print(f'PASS {fmt}: prior 256 leaf orbit updates, zero rejects and16 HUDs exact')
   else:print(f'PASS {fmt}: 24 earlier side-route states exact')
  for mode,tag,nframes in [('sandrock','SANDROCKPACKET ',256),('sandplant','SANDPACKET ',256),('sandlight','SANDLIGHTPACKET ',256),('escortpacket','PACKET ',2816),('escortfirstpacket','PACKET ',256)]:
   d=a.capture_root/f'{mode}-{fmt}';b=a.packet_baseline/f'{mode}-{fmt}'
   old=lines(b,tag);new=lines(d,tag);assert len(old)==len(new)==nframes and old==new and all(int(q[-1])==0 for q in new)
   fs=sorted(d.glob('*.ppm'));assert all(f.read_bytes()==(b/f.name).read_bytes() for f in fs)
   print(f'PASS {fmt}: {mode} {nframes} exact counter updates, zero rejects, all {len(fs)} actual images byte-identical')
if a.baseline_full:
 paths=sorted(x for x in a.capture_root.glob('*.ppm') if not x.name.startswith('fire-') and (a.baseline_full/x.name).is_file());assert len(paths)>100
 diff=[x.name for x in paths if x.read_bytes()!=(a.baseline_full/x.name).read_bytes()];assert not diff,diff
 print(f'PASS {len(paths)} matching full-suite non-Area9 captures byte-identical across old/new build')

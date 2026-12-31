"""Actual native side edge support at the existing Area9 collision widths."""
from pathlib import Path
import argparse,hashlib
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','old_off','new_off','closed'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v102/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,default=Path('release/v102/fire-corridor-prep/organic/tests/psx_harness.c'))
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--packet-baseline',type=Path,default=Path('release/v102/fire-corridor-prep/organic/build'))
p.add_argument('--baseline-full',type=Path)
p.add_argument('--skip-full',action='store_true')
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(new)==set(old) and {k for k in old if old[k]!=new[k]}=={'fire_scene.h'}
s=(a.source_baseline/'fire_scene.h').read_text();n=(a.source_current/'fire_scene.h').read_text()
closed=(a.closed.parent/'src/fire_scene.h').read_text()
f='int w=fire_halfwidth(z),ww=fire_halfwidth(zz);'
assert s.count(f)==2
ss=s.replace(f,'int w=fire_halfwidth(z),ww=fire_halfwidth(zz-1);')
i=closed.index(' // Close the vertical side returns');j=closed.index(' // Distinct yellow faceted side opening',i)
assert closed[:i]+closed[j:]==ss
assert 'static const short steps_z[]={620,1100,2080,2900,3880};' in closed[i:j]
assert 'int z=steps_z[k],w=fire_halfwidth(z-1),ww=fire_halfwidth(z);' in closed[i:j]
assert 'fire_litquad(a,b,c,d,mat,1)' in closed[i:j]
# All collision, player/HUD logic, texture data unchanged. The local
# vertex tint cache reuses b/c across the two triangles of each quad.
i=closed.index('static void fire_gttri(');j=closed.index('static void fire_growth(',i)
k=n.index('static void fire_gttri(');l=n.index('static void fire_growth(',k)
assert closed[:i]==n[:k] and closed[j:]==n[l:]
x=closed[i:j]
x=x.replace('int u2,int v2,int wall){','int u2,int v2,int wall,unsigned *ca,unsigned *cb,unsigned *cc){',1)
x=x.replace('unsigned ca=fire_light(a.x,a.z,a.y,wall),cb=fire_light(b.x,b.z,b.y,wall),cc=fire_light(c.x,c.z,c.y,wall);','if(*ca==0xffffffffu)*ca=fire_light(a.x,a.z,a.y,wall);\n if(*cb==0xffffffffu)*cb=fire_light(b.x,b.z,b.y,wall);\n if(*cc==0xffffffffu)*cc=fire_light(c.x,c.z,c.y,wall);\n unsigned aa=*ca,bb=*cb,dd=*cc;')
x=x.replace('ca>>16,(ca>>8)&255,ca&255','aa>>16,(aa>>8)&255,aa&255').replace('cb>>16,(cb>>8)&255,cb&255','bb>>16,(bb>>8)&255,bb&255').replace('cc>>16,(cc>>8)&255,cc&255','dd>>16,(dd>>8)&255,dd&255')
x=x.replace('fire_gttri(a,b,c,ul,v,ur,v,ul,vr,wall);fire_gttri(b,d,c,ur,v,ur,vr,ul,vr,wall);','unsigned ca=0xffffffffu,cb=0xffffffffu,cc=0xffffffffu,cd=0xffffffffu;\n fire_gttri(a,b,c,ul,v,ur,v,ul,vr,wall,&ca,&cb,&cc);fire_gttri(b,d,c,ur,v,ur,vr,ul,vr,wall,&cb,&cd,&cc);')
assert x==n[k:l]
h=a.new_harness.read_text();i=h.index(' if(argc>4&&!strcmp(argv[4],"fireboundary"))');j=h.index(' if(argc>4&&!strcmp(argv[4],"menuatlas"))',i)
assert h[:i]+h[j:]==a.old_harness.read_text()
print('PASS only render floor/wall ends and side returns change; native shared vertex tint cache, optional route; all movement, collision, HUD logic and texture words exact')
# Analytical reproduction of the existing integer collision widths.
def width(z):return 330 if z<620 else 410 if z<1100 else 470 if z<2080 else 560 if z<2900 else 520 if z<3880 else 370
assert 'static int fire_halfwidth(int z){return z<620?330:z<1100?410:z<2080?470:z<2900?560:z<3880?520:370;}' in s
def segs(stride):
 z=-240
 while z<4660:
  zz=min(z+stride,4660)
  for b in (620,1100,2080,2900,3880,3370,3730):
   if z<b<zz:zz=b
  yield z,zz
  z=zz
oldwidth={}
for step in (110,140):
 for z,zz in segs(step):
  for q in range(z,zz):
   oldval=width(z)+(width(zz)-width(z))*(q-z)/(zz-z)
   newval=width(z)+(width(zz-1)-width(z))*(q-z)/(zz-z)
   assert newval==width(q)
   if step==110 and q in (610,3860):oldwidth[q]=oldval
assert abs(oldwidth[610]-401.111111)<.001 and oldwidth[3860]==445
print('PASS all 4,900 integer Z slices in both floor and wall mesh align to existing collision (outer support); old z610 visible 401.11 vs collision330, old z3860 floor445 vs collision520; corrected widths330 and520')
for base,off in [(a.source_baseline,a.old_off.parent/'src'),(a.source_current,a.new_off.parent/'src')]:
 b=files(base);m=files(off);assert set(b)==set(m) and {k for k in b if b[k]!=m[k]}=={'fire_scene.h'}
 t=(base/'fire_scene.h').read_text();f='static void fire_litquad(Pos a,Pos b,Pos c,Pos d,int mat,int wall){'
 assert (off/'fire_scene.h').read_text()==t.replace(f,f+'\n return; /* diagnostic: suppress lit corridor surfaces only */')
print('PASS independent old/new lit-surface-off diagnostics')
def rgb(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def lines(p,tag):return [l.split() for l in (p/'trace.log').read_text().splitlines() if l.startswith(tag)]
def hud(ref,expected):
 r=rgb(ref)[11:43,18:82];rr,gg,bb=r.transpose(2,0,1);m=((rr>100)&(rr>gg*1.6)&(rr>bb*1.8))|((rr>100)&(gg>100)&(bb>110));assert int(m.sum())==expected
 return r,m
for fmt in ('exe','cue'):
 for mode,tag,count in [('fireboundary','FIREBOUNDARY',24),('firecorridor','FIRECORRIDOR',58)]:
  roots=(a.baseline,a.capture_root,a.old_off,a.new_off);dirs=[d/f'{mode}-{fmt}' for d in roots];b,c,o,n=dirs
  rows=[[l.rsplit(' polys ',1)[0] for l in (d/'trace.log').read_text().splitlines() if l.startswith(tag+' ')] for d in dirs]
  assert all(q==rows[0] for q in rows) and len(rows[0])==count
  total=changed=0
  fs=sorted(b.glob('*.ppm'));assert len(fs)==count
  for f in fs:
   x,y,h,k=[rgb(d/f.name) for d in dirs];assert np.array_equal(h,k),f
   dif=(x!=y).any(2);u=(x!=h).any(2)|(y!=k).any(2);assert not (dif&~u).any(),f
   total+=int(dif.sum());changed+=int(dif.any())
   for root,im in zip(roots,(x,y,h,k)):assert np.array_equal(im,rgb(root/f'{mode}-{"cue" if fmt=="exe" else "exe"}'/f.name)),(root,f)
   assert (c/f.name).read_bytes()==(a.closed/f'{mode}-{fmt}'/f.name).read_bytes(),f
  print(f'PASS {fmt} {mode}: {count} matched actual views, {changed} changed, all {total:,} changes confined to lit surface support; off backgrounds, game state and optimized/unoptimized closed images exact')
  r5,m5=hud(a.packet_baseline/f'sandrock-{fmt}'/'sandrock-top.ppm',615);r4,m4=hud(a.packet_baseline/f'escortpacket-{fmt}'/'escortpacket-interior-center-008.ppm',615)
  if mode=='fireboundary':
   r0,m0=hud(a.packet_baseline/f'firecorridor-{fmt}'/'firecorridor-late-rings.ppm',626)
   pos={'early-edge':(330,610,5),'early-edge-close':(330,610,5),'late-support':(500,3860,0),'late-support-close':(500,3860,0),'late-edge':(520,3860,0),'narrow-block':(520,3870,0),'narrow-enter':(370,3880,0)}
   for t,(x,z,hp) in pos.items():
    line=next(l for l in rows[0] if l.startswith(f'FIREBOUNDARY {t} '))
    assert f'root {x} 0 {z} ' in line and f'hp {hp} ' in line
    r,m=(r5,m5) if hp==5 else (r0,m0);f=c/f'fireboundary-{t}.ppm'
    assert ((rgb(f)[11:43,18:82]==r).all(2)&m).sum()==m.sum(),f
   print(f'PASS {fmt}: seven held-out side/narrowing positions, exact 5/5 or 0/5 HUD, original input/collision states')
  else:
   bench=lines(c,'FIREBENCH ');assert len(bench)==3 and all(q[5]=='100' and q[-1]=='0' for q in bench)
   print(f'PASS {fmt}: restored all three actual 100/600 VBlank benchmarks',bench)
   old=lines(b,'FIREPACKET ');new=lines(c,'FIREPACKET ');assert len(old)==len(new)==512 and [q[:6] for q in old]==[q[:6] for q in new] and all(int(q[-1])==0 for q in new)
   for label,r,m in [('entry',r5,m5),('red',r4,m4)]:
    fs=sorted(c.glob(f'firecorridor-{label}-orbit-*.ppm'));assert len(fs)==16
    for f in fs:assert ((rgb(f)[11:43,18:82]==r).all(2)&m).sum()==615,f
   print(f'PASS {fmt}: 512 entry/red normal/close orbit updates, zero rejects peak {max(int(q[7]) for q in new)} of114688 and all32 HUD masks exact')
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

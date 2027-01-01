"""Actual native three-site arched relief proof; reference C1522/1540."""
from pathlib import Path
import argparse,hashlib,re
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for n in ('baseline','candidate','neutral'):p.add_argument(n,type=Path)
a=p.parse_args()
def sources(r):return {f.name:hashlib.sha256(f.read_bytes()).digest()for f in(r/'src').iterdir()if f.is_file()}
old,new,off=map(sources,(a.baseline,a.candidate,a.neutral))
assert new.keys()-old.keys()=={'moon_relief_texture.h'} and old.keys()==off.keys() and old.keys()<=new.keys()
assert {n for n in old if old[n]!=new[n]}=={'moon_scene.h'}
assert {n for n in old if old[n]!=off[n]}=={'moon_scene.h'}
b=(a.baseline/'src/moon_scene.h').read_text();c=(a.candidate/'src/moon_scene.h').read_text();z=(a.neutral/'src/moon_scene.h').read_text()
i=b.index('static void moon_relief(');j=b.index('static void moon_polyball(',i)
ci=c.index('/* C 1522 and 1540: carved arched stone ornament');cj=c.index('static void moon_polyball(',ci)
pre=c[:ci].replace('#include "moon_relief_texture.h"\n','').replace('moon_page,moon_platform_page,moon_chamber_page,moon_relief_page;','moon_page,moon_platform_page,moon_chamber_page;').replace('RECT r={960,256,32,32};LoadImage(&r,(const uint32_t*)moon_relief_tex);DrawSync(0);moon_relief_page=getTPage(2,0,960,256);','')
assert pre==b[:i] and c[cj:]==b[j:]
assert z==b[:i]+'static void moon_relief(int x,int z,int green,int axis){(void)x;(void)z;(void)green;(void)axis;}\n'+b[j:]
assert (a.baseline/'tests/psx_harness.c').read_bytes()==(a.candidate/'tests/psx_harness.c').read_bytes()
raw=(a.candidate/'src/moon_relief_texture.h').read_text();v=[int(x,16)for x in re.findall(r'0x[0-9a-f]{4}',raw)];assert len(v)==1024 and all(v) and len(set(v))>10
# Relief depth calls are restricted to the authored interval 6..29. The
# three native wall planes and root clearance are explicit in moon_old_floor.
assert 'int height=3+((dep-6)*(axis||x>=0?7:17))/23;' in c
for x,z0,axis,wall,limit,sign in [(-1465,700,0,-1480,-1420,1),(-1280,2405,1,2420,2370,-1),(999,2335,0,1020,970,-1)]:
 for dep in range(6,30):
  h=3+(dep-6)*(7 if axis or x>=0 else 17)//23
  surface=wall+sign*h
  assert abs(surface-limit)>=40 and h>=3
assert 'int bias=(axis?abs_i(player.z-z):abs_i(player.x-x))>120?6:-3;' in c
print('PASS only the three-site relief renderer and new independent 32x32 RGB555 locally loaded material change; all gameplay/collision source identical; geometric wall-root clearance at least 40 units')
def img(f):return np.array(Image.open(f).convert('RGB')).astype(int)
def lines(d,tag):return [l for l in(d/'trace.log').read_text().splitlines()if l.startswith(tag)]
def norm(s,rx):return re.sub(rx,'',s)
def exact(x,y,count):
 n={f.name for f in x.glob('*.ppm')};assert len(n)==count and n=={f.name for f in y.glob('*.ppm')};assert all((x/f).read_bytes()==(y/f).read_bytes()for f in n)
for fmt in('exe','cue'):
 full=[[l for l in(r/'build'/f'test-{fmt}.log').read_text().splitlines()if l.startswith(('PASS','bird '))]for r in(a.baseline,a.candidate)]
 assert len(full[0])==len(full[1])==246 and full[0]==full[1]
 d=[r/'build'/f'moonrelief-{fmt}'for r in(a.baseline,a.candidate,a.neutral)]
 records=[lines(q,'MOONCORRIDOR ')for q in d]
 assert all(len(q)==73 for q in records)
 assert [norm(s,r' polys \d+')for s in records[0]]==[norm(s,r' polys \d+')for s in records[1]]
 # Omitted geometry draws faster: compare matching local static poses,
 # not its phase-dependent raw frame counts.
 assert all([norm(s,r' polys \d+| frame \d+')for s in q]==[norm(s,r' polys \d+| frame \d+')for s in records[0]]for q in records)
 orbit=[lines(q,'MOONPACKET ')for q in d[:2]];assert len(orbit[0])==len(orbit[1])==1024
 assert [norm(s,r' bytes \d+')for s in orbit[0]]==[norm(s,r' bytes \d+')for s in orbit[1]]
 assert all(s.endswith(' drop 0')for q in orbit for s in q)
 bench=[lines(q,'MOONBENCH ')for q in d[:2]]
 assert len(bench[0])==len(bench[1])==4
 assert [norm(s,r' max polygons \d+')for s in bench[0]]==[norm(s,r' max polygons \d+')for s in bench[1]]
 names={f.name for f in d[0].glob('*.ppm')};assert len(names)==73 and all({f.name for f in q.glob('*.ppm')}==names for q in d)
 changed=total=0
 for name in sorted(names):
  u,v,w=[img(q/name)for q in d];diff=np.any(u!=v,2);m=np.any(u!=w,2)|np.any(v!=w,2)
  assert not np.any(diff&~m),name
  changed+=int(diff.any());total+=int(diff.sum())
  if not name.startswith(('mooncorridor-room','mooncorridor-side','mooncorridor-third','mooncorridor-gold','mooncorridor-relief','mooncorridor-bend')):assert not diff.any(),name
 assert changed>=30 and total>0
 if fmt=='cue':
  for r in(a.baseline,a.candidate,a.neutral):exact(r/'build/moonrelief-exe',r/'build/moonrelief-cue',73)
 load=[r/'build'/f'moonload-{fmt}'for r in(a.baseline,a.candidate)]
 for tag in ('MOONLOAD ','MOONPHASE '):assert lines(load[0],tag)==lines(load[1],tag)
 exact(load[0],load[1],9)
 print(f'PASS {fmt}: 73 matched native views, {changed} changed / {total} relief-local pixels inside paired omission support; 1024 orbit states exact except packet bytes, zero drops; four benchmarks retain update rate, 9 load snapshots exact, 240 controls and bird traces exact')
x,y=a.baseline/'build',a.candidate/'build'
names={f.name for f in x.glob('*.ppm')};assert len(names)==320 and names=={f.name for f in y.glob('*.ppm')}
changed=total=0
for name in sorted(names):
 u,v=img(x/name),img(y/name);diff=np.any(u!=v,2)
 if diff.any():
  assert name.startswith('moon-'),name
  changed+=1;total+=int(diff.sum())
assert changed>=15
exact(a.candidate/'build/full-exe',a.candidate/'build/full-cue',320)
print(f'PASS 320 full controller-suite images: {changed} local moon relief changes, {total} pixels, {320-changed} byte-identical; EXE/CUE exact')

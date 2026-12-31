"""Swept-back feline ear silhouette, native independent ear-only marker proof."""
from pathlib import Path
import argparse,hashlib,re
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path);p.add_argument('old_marker',type=Path);p.add_argument('new_marker',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v076/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--source-frames',type=Path)
p.add_argument('--head-marker',type=Path,default=Path('release/v076/diag-new/build'))
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(old)==set(new) and {k for k in old if old[k]!=new[k]}=={'cat_scene.h'}
s=(a.source_baseline/'cat_scene.h').read_text();n=(a.source_current/'cat_scene.h').read_text()
o=''' // The source shows a broad pale triangular inner ear in frontal
 // views, red outer folds from the rear. Give each a closed folded rim,
 // not an edge-on dark triangle.
 for(int side=-1;side<=1;side+=2){
  Pos a={side*12,-150,176},b={side*36,-143,167},c={side*43,-187,154};
  Pos d={side*13,-148,143},e={side*34,-143,143},f={side*43,-187,146};'''
q=''' // C460.75/462.00: the red ear points sweep back in profile;
 // J32/37 still show pale triangular inner ears from the front.
 // Keep the folded rim and bases, lower and sweep only the tips.
 for(int side=-1;side<=1;side+=2){
  Pos a={side*12,-150,176},b={side*36,-143,167},c={side*47,-174,126};
  Pos d={side*13,-148,143},e={side*34,-143,143},f={side*47,-174,118};'''
assert s.count(o)==1 and n==s.replace(o,q).replace('k={side*40,-182,156};','k={side*43,-170,130};')
print('PASS only three symmetric ear-tip vertices changed; ear roots, triangle topology, palettes, head vertex cache, eyes, cheeks, UVs, snout, body/tail, gameplay and all other source files exact')
for base,mark in [(a.source_baseline,a.old_marker.parent/'src'),(a.source_current,a.new_marker.parent/'src')]:
 b,m=files(base),files(mark)
 assert set(b)==set(m) and {k for k in b if b[k]!=m[k]}=={'cat_scene.h'}
 s=(base/'cat_scene.h').read_text();o='if(side>0)cat_head_tri(a,b,c,rgb);else cat_head_tri(a,c,b,rgb);'
 assert s.count(o)==1 and (mark/'cat_scene.h').read_text()==s.replace(o,o.replace('rgb','0xff00ff'))
print('PASS old and new diagnostics mark only ear triangles, not face atlas or any other model geometry/material')
def rgb(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def marker(im):
 r,g,b=im.transpose(2,0,1);return (r>=200)&(b>=200)&(g<=24)
def colors(im):
 r,g,b=im.transpose(2,0,1)
 pale=(r>85)&(g>100)&(b>100)&(r<g+70)&(r<b+65)
 red=(r>55)&(r>g*1.5)&(r>b*1.5)
 green=(g>r*1.35)&(g>b*1.35)&(g>55)
 return pale,red,green
# Approximate, manually sampled visible far ear tip -> green eye center
# on two C profile/three-quarter frames. These are illustrative
# perspective-dependent landmarks, not a reconstruction accuracy score.
source=[('C460.75.png',(149,185),(201,215)),('C462.00.png',(159,187),(192,219))]
if a.source_frames:
 for f,tip,eye in source:
  z=rgb(a.source_frames/f);pal,red,green=colors(z)
  x,y=tip;X,Y=eye
  assert red[max(0,y-3):y+4,max(0,x-3):x+4].any(),(f,tip)
  assert green[Y-6:Y+7,X-6:X+7].any(),(f,eye)
for f,tip,eye in source:
 dx=eye[0]-tip[0];dy=eye[1]-tip[1];print(f'SOURCE {f}: approximate rearward / rise {dx}/{dy} = {dx/dy:.2f} (perspective-dependent; local landmark)')
prefixes={'catmodel':'CATMODEL ','catframe':'CATFRAME ','pondjump':'PONDJUMP ','pondjump-side':'PONDJUMP ','pondgems':'PONDGEMS ','pondcross':'PONDCROSS ','pondwalkoff':'PONDWALKOFF ','pondcap':'PONDCAP '}
def trace(p,pref):return [l for l in (p/'trace.log').read_text().splitlines() if l.startswith(pref)]
def normalized(rows):return [re.sub(r' polys \d+','',r) for r in rows]
def polys(rows):return [int(m.group(1)) for r in rows if (m:=re.search(r' polys (\d+)',r))]
total=0;totalchanges=0;totalviews=0
for mode,wanted in [('catmodel',8),('catframe',52),('pondjump',23),('pondjump-side',23),('pondgems',10),('pondcross',5),('pondwalkoff',10),('pondcap',12)]:
 for fmt in ('exe','cue'):
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}'
  d=a.old_marker/f'{mode}-exe';e=a.new_marker/f'{mode}-exe'
  rr,ss,dd,ee=[trace(z,prefixes[mode]) for z in (b,c,d,e)]
  assert normalized(rr)==normalized(ss)==normalized(dd)==normalized(ee),(mode,fmt,[(w,x,y,z) for w,x,y,z in zip(*map(normalized,(rr,ss,dd,ee))) if len({w,x,y,z})>1][:4])
  po,pn,pd,pe=map(polys,(rr,ss,dd,ee))
  assert len(po)==len(pn)==len(pd)==len(pe)
  v=max((abs(x-y) for x,y in zip(po,pn)),default=0)
  assert v<=20,(mode,fmt,v)
  fs=sorted(b.glob('*.ppm'));assert len(fs)==wanted
  changed=0;pixels=0
  for f in fs:
   x,y,z,q=[rgb(t) for t in (f,c/f.name,d/f.name,e/f.name)]
   assert np.array_equal(y,rgb(a.capture_root/f'{mode}-{"cue" if fmt=="exe" else "exe"}'/f.name)),(mode,f.name)
   dif=(x!=y).any(2);u=marker(z)|marker(q)
   assert not (dif&~u).any(),(mode,fmt,f.name,int((dif&~u).sum()),int(dif.sum()))
   changed+=int(dif.any());pixels+=int(dif.sum())
  print(f'PASS {fmt} {mode}: {wanted} matched controller views, {changed} changed, {pixels} changed pixels all in union of old/new native ear masks, simulation trace exact, max packet delta {v}')
  if fmt=='exe':total+=wanted;totalchanges+=pixels;totalviews+=changed
print(f'PASS {total} matched poses per format ({totalviews} changed views, {totalchanges} visible changed pixels)')
# Native ear sweep and exactly retained green eyes. The previous whole
# head marker defines a fixed head region; ear-only masks measure the
# new and old tip projection without mixing body or tail.
for fmt in ('exe','cue'):
 b=a.baseline/f'catmodel-{fmt}';c=a.capture_root/f'catmodel-{fmt}'
 d=a.old_marker/'catmodel-exe';e=a.new_marker/'catmodel-exe';h=a.head_marker/'catmodel-exe'
 ratios=[]
 for i in range(8):
  f=f'catmodel-{i}.ppm';x,y=rgb(b/f),rgb(c/f);om,nm=marker(rgb(d/f)),marker(rgb(e/f));hm=marker(rgb(h/f))
  px,rx,gx=colors(x);py,ry,gy=colors(y)
  assert np.array_equal(gx&hm,gy&hm),(fmt,i)
  white=(int((px&om).sum()),int((py&nm).sum()))
  red=(int((rx&om).sum()),int((ry&nm).sum()))
  print(f'CATEAR {fmt} orbit {i}: visible pale {white}, red {red}, green eye pixels {int((gx&hm).sum())} unchanged')
  if i in (3,4,5):assert min(white)>0,(i,white)
  if i==0:assert white[1]<red[1]*.1
  if i in (2,6):
   ey,ex=np.where(gx&hm);assert len(ex)>0;eye=(float(ex.mean()),float(ey.mean()))
   values=[]
   for mask in (om,nm):
    ys,xs=np.where(mask);assert len(xs)>20
    # Foremost point of highest ear tip row (rear side if tied).
    y0=int(ys.min());xx=xs[ys==y0]
    x0=int(xx.max() if i==2 else xx.min())
    dx=(x0-eye[0]) if i==2 else (eye[0]-x0);dy=eye[1]-y0
    assert dx>0 and dy>0,(i,eye,x0,y0,dx,dy)
    values.append((dx,dy,dx/dy,x0,y0))
   ratios.append((values[0][2],values[1][2]))
   assert values[1][2]>values[0][2],(i,values)
   print(f'PASS {fmt} side {i}: projected ear tip rearward/rise {values[0][2]:.3f} -> {values[1][2]:.3f}; eye centroid {eye}; tip {values[0][3:]} -> {values[1][3:]}')
 assert np.mean([r[1] for r in ratios])>np.mean([r[0] for r in ratios])
 print(f'PASS {fmt}: mean native side ear-tip sweep ratio {np.mean([r[0] for r in ratios]):.3f} -> {np.mean([r[1] for r in ratios]):.3f}; all green-eye pixels exact')
for fmt in ('exe','cue'):
 total_exact=0
 for mode,wanted in [('horizon',26),('forestreplay',2),('menuatlas',14)]:
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}'
  fs=list(b.glob('*.ppm'));assert len(fs)==wanted
  for f in fs:
   x,y=rgb(f),rgb(c/f.name)
   if f.name=='matlas-cat.ppm':
    d=a.old_marker/'menuatlas-exe';e=a.new_marker/'menuatlas-exe'
    assert trace(b,'MATLAS ')==trace(c,'MATLAS ')==trace(d,'MATLAS ')==trace(e,'MATLAS ')
    m=(x!=y).any(2);assert not (m&~(marker(rgb(d/f.name))|marker(rgb(e/f.name)))).any()
    print(f'PASS {fmt} menu route cat entry {m.sum()} changed ear-only pixels')
   else:assert np.array_equal(x,y),(fmt,mode,f.name);total_exact+=1
 assert total_exact==41
 log=(a.capture_root/f'test-{fmt}.log').read_text()
 assert sum(x.startswith('PASS') for x in log.splitlines())==240
 for area,updates,oldpoly in [('witch',300,1286),('pond',300,932)]:
  m=re.search(rf'PASS C {area} 600 VBlanks, updates {updates} max polygons (\d+) overflow 0',log);assert m,(fmt,area)
  assert abs(int(m[1])-oldpoly)<=20
 assert 'PASS C daylight 600 VBlanks updates 150 max polygons 1437 overflow 0' in log
 assert 'bird approach move: 232 VBlanks, 45 simulation updates, x1485 z5583 y-310' in log
 print(f'PASS {fmt}: 240 controls, all benchmark update thresholds unchanged, 41 non-cat day/menu views exact')

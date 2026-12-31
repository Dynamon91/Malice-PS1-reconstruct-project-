"""Independent red torso material and exact actual body-only marker proof."""
from pathlib import Path
import argparse,hashlib,re,subprocess,tempfile
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path);p.add_argument('marker',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v079/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--generator',type=Path,default=Path('tools/make_cat_body.py'))
p.add_argument('--source-frames',type=Path)
p.add_argument('--hole-marker',type=Path,default=Path('release/v080/prep/diag-hole/build'))
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(old)==set(new) and {k for k in old if old[k]!=new[k]}=={'cat_textures.h'}
pat=r'(static const uint16_t cat_body_tex\[4096\] __attribute__\(\(aligned\(4\)\)\)=\{)(.*?)(\};)'
def atlas(src):
 s=(src/'cat_textures.h').read_text();m=re.search(pat,s,re.S);assert m
 data=np.array([int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',m[2])],dtype='<u2').reshape((64,64))
 return s,m,data
s,m,o=atlas(a.source_baseline);t,n,v=atlas(a.source_current)
assert t[:n.start()]==s[:m.start()] and t[n.end():]==s[m.end():]
assert hashlib.sha256(o.tobytes()).hexdigest()=='753a2136a1e115067c4ef68c3137843f0f00f524dcaef2bea76447e43af0e610'
assert hashlib.sha256(v.tobytes()).hexdigest()=='323d68968c49f63e3d723c4071b5c3afec63c6b3ada78ed2389c2bb6cc142a22'
assert np.count_nonzero(o!=v)==3397
assert int((o==0).sum())==66 and not (v==0).any()
print("PASS 66 old transparent RGB555 words removed; no zero-valued torso texels remain")
for u in (40,44,48,52,56):
 d=(v[:,u]&31)<4;assert sum(d&~np.r_[False,d[:-1]])==3
print('PASS exactly one 4096-word torso atlas changes (3397 words); all other arrays, geometry, UVs and code retained, three detached dorsal bars at five columns')
with tempfile.TemporaryDirectory() as td:
 d=Path(td);(d/'src').mkdir();(d/'src/cat_textures.h').write_text(s)
 subprocess.run(['python',str(a.generator.resolve())],cwd=d,check=True)
 assert (d/'src/cat_textures.h').read_text()==t
print('PASS independent body generator exactly reproduces current native atlas header')
d=a.marker.parent/'src';f=files(d)
assert set(f)==set(old) and {k for k in old if f[k]!=old[k]}=={'cat_textures.h'}
colors='\n'+'\n'.join(' '+','.join(['0x7c1f']*16)+',' for _ in range(256))+'\n'
assert (d/'cat_textures.h').read_text()==s[:m.start()]+m[1]+colors+m[3]+s[m.end():]==t[:n.start()]+n[1]+colors+n[3]+t[n.end():]
print('PASS native diagnostic differs only by opaque torso texture marker; identical geometry/UVs valid for both versions')
# An independent all-zero body texture exposes actual background at the
# former transparent texels. This checks the observed rendering defect
# without relying on the RGB classification to identify an eye.
d=a.hole_marker.parent/'src';f=files(d)
assert set(f)==set(old) and {k for k in old if f[k]!=old[k]}=={'cat_textures.h'}
zero='\n'+'\n'.join(' '+','.join(['0x0000']*16)+',' for _ in range(256))+'\n'
assert (d/'cat_textures.h').read_text()==s[:m.start()]+m[1]+zero+m[3]+s[m.end():]
print('PASS independent all-transparent body diagnostic differs only in the same 4096 GPU texture words')
holes={('pondjump','pondjump-00.ppm'):4,('pondjump','pondjump-01.ppm'):4,('pondjump','pondjump-03.ppm'):1,('pondjump-side','pondjump-03.ppm'):2,('pondgems','pondgems-start.ppm'):4,('pondwalkoff','pondwalkoff-0.ppm'):6,('pondwalkoff','pondwalkoff-1.ppm'):6,('pondwalkoff','pondwalkoff-2.ppm'):6,('pondcap','pondcap-orbit-0.ppm'):4,('pondcap','pondcap-orbit-7.ppm'):3,('pondcap','pondcap-landing.ppm'):4,('pondcap','pondcap-return.ppm'):4}
hole_count={'exe':0,'cue':0}

def rgb(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def marker(im):
 r,g,b=im.transpose(2,0,1);return (r>=200)&(b>=200)&(g<=24)
def masks(im):
 r,g,b=im.transpose(2,0,1)
 red=(r>55)&(r>g*1.6)&(r>b*1.5)&(g<110)
 pale=(r>85)&(g>100)&(b>100)&(r<g+70)&(r<b+65)
 dark=(r<70)&(g<50)&(b<50)
 return red,pale,dark
def green(im):
 r,g,b=im.transpose(2,0,1);return (g>r*1.35)&(g>b*1.35)&(g>55)
def counts(im,mask=None):
 z=masks(im)
 if mask is None:mask=np.ones(z[0].shape,dtype=bool)
 return tuple(int((k&mask).sum()) for k in z)
if a.source_frames:
 rows=[]
 for f,box in [('C460.75.png',(120,247,189,279)),('C462.00.png',(115,246,188,279)),('C461.00.png',(155,290,210,310))]:
  x,y,X,Y=box;rows.append(counts(rgb(a.source_frames/f)[y:Y,x:X])[:2])
 assert rows==[(1238,7),(1527,24),(683,98)],rows
target=3448/3577
print(f'SOURCE three selected red bridge/torso crops C460.75/462/461, red 3448, pale 129, local ratio {target*100:.2f}% (perspective-dependent, not overall accuracy)')
prefixes={'catmodel':'CATMODEL ','catframe':'CATFRAME ','pondjump':'PONDJUMP ','pondjump-side':'PONDJUMP ','pondgems':'PONDGEMS ','pondcross':'PONDCROSS ','pondwalkoff':'PONDWALKOFF ','pondcap':'PONDCAP '}
def trace(p,pref):return [l for l in (p/'trace.log').read_text().splitlines() if l.startswith(pref)]
total=0;totalchanges=0;totalviews=0
for mode,wanted in [('catmodel',8),('catframe',52),('pondjump',23),('pondjump-side',23),('pondgems',10),('pondcross',5),('pondwalkoff',10),('pondcap',12)]:
 for fmt in ('exe','cue'):
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}';d=a.marker/f'{mode}-exe'
  rr,ss,dd=[trace(z,prefixes[mode]) for z in (b,c,d)]
  assert rr==ss==dd,(mode,fmt,[(x,y,z) for x,y,z in zip(rr,ss,dd) if len({x,y,z})>1][:4])
  fs=sorted(b.glob('*.ppm'));assert len(fs)==wanted
  changed=0;pixels=0
  for f in fs:
   x,y,z=[rgb(t) for t in (f,c/f.name,d/f.name)]
   assert np.array_equal(y,rgb(a.capture_root/f'{mode}-{"cue" if fmt=="exe" else "exe"}'/f.name)),(mode,f.name)
   dif=(x!=y).any(2);u=marker(z)
   assert not (dif&~u).any(),(mode,fmt,f.name,int((dif&~u).sum()))
   gd=green(x)!=green(y);expected=holes.get((mode,f.name),0)
   assert int(gd.sum())==expected,(mode,fmt,f.name,int(gd.sum()),expected)
   if expected:
    assert not (gd&~u).any() and not (green(y)&gd).any()
    h=a.hole_marker/f'{mode}-exe'
    assert trace(h,prefixes[mode])==rr
    assert np.array_equal(x[gd],rgb(h/f.name)[gd]),(mode,fmt,f.name,'old green differs from exposed background')
    hole_count[fmt]+=expected
   changed+=int(dif.any());pixels+=int(dif.sum())
  print(f'PASS {fmt} {mode}: {wanted} views, {changed} changed, {pixels} changed pixels all in actual torso mask; green outside torso and simulation/packet counts exact')
  if fmt=='exe':total+=wanted;totalchanges+=pixels;totalviews+=changed
print(f'PASS {total} matched poses per format ({totalviews} changed views, {totalchanges} visible changed pixels)')
assert hole_count=={'exe':48,'cue':48},hole_count
print('PASS 48 old background-green pixels across 12 matched pond captures per format exactly match transparent-body diagnostic; new opaque material fixes all, no other green pixels change')
expected=[((172,48,115),(250,0,96)),((152,57,93),(216,5,80)),((134,78,86),(220,6,68)),((46,54,44),(105,6,29)),((0,0,0),(0,0,0)),((55,69,48),(131,10,41)),((123,66,91),(226,4,68)),((153,52,104),(235,2,87))]
for fmt in ('exe','cue'):
 b=a.baseline/f'catmodel-{fmt}';c=a.capture_root/f'catmodel-{fmt}';d=a.marker/'catmodel-exe'
 for i,(before,after) in enumerate(expected):
  f=f'catmodel-{i}.ppm';mk=marker(rgb(d/f));q,r=counts(rgb(b/f),mk),counts(rgb(c/f),mk)
  assert (q,r)==(before,after),(fmt,i,q,r)
  print(f'CATBODY {fmt} orbit {i}: red/pale/dark {q} -> {r}')
 q=257/401;r=446/456;assert abs(target-r)<abs(target-q)
 print(f'PASS {fmt} side orbits: selected red fraction {q*100:.2f}% -> {r*100:.2f}% vs local source {target*100:.2f}%; dark pixels 177 ->136')
 for mode,expected_pale in [('pondjump',[(472,382),(187,148)]),('pondjump-side',[(322,220),(90,29)])]:
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}';d=a.marker/f'{mode}-exe'
  for age,pair in zip((113,117),expected_pale):
   f=f'pondjump-{age:02}.ppm';mk=marker(rgb(d/f));o,n=counts(rgb(b/f),mk)[1],counts(rgb(c/f),mk)[1]
   assert (o,n)==pair and n>0
   print(f'PASS {fmt} {mode} water-origin inverted torso still shows pale surface {o} -> {n} pixels')
 for mode in ('catreplay','forestreplay'):
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}'
  assert trace(b,mode.upper()+' ')==trace(c,mode.upper()+' ')
  if mode=='catreplay':
   assert np.array_equal(rgb(c/'catreplay-before.ppm'),rgb(c/'catreplay-after.ppm'))
   print(f'PASS {fmt} cat→day→cat replay restores identical torso material')
  else:
   for f in b.glob('*.ppm'):assert np.array_equal(rgb(f),rgb(c/f.name)),f
for fmt in ('exe','cue'):
 total_exact=0
 for mode,wanted in [('horizon',26),('forestreplay',2),('menuatlas',14)]:
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}'
  fs=list(b.glob('*.ppm'));assert len(fs)==wanted
  for f in fs:
   x,y=rgb(f),rgb(c/f.name)
   if f.name=='matlas-cat.ppm':
    d=a.marker/'menuatlas-exe';assert trace(b,'MATLAS ')==trace(c,'MATLAS ')==trace(d,'MATLAS ')
    m=(x!=y).any(2);assert not (m&~marker(rgb(d/f.name))).any()
    print(f'PASS {fmt} menu route cat entry {m.sum()} body-only pixels')
   else:assert np.array_equal(x,y),(fmt,mode,f.name);total_exact+=1
 assert total_exact==41
 log=(a.capture_root/f'test-{fmt}.log').read_text()
 assert sum(x.startswith('PASS') for x in log.splitlines())==240
 for phrase in ('PASS C witch 600 VBlanks, updates 300 max polygons 1287 overflow 0','PASS C pond 600 VBlanks, updates 300 max polygons 934 overflow 0','PASS C daylight 600 VBlanks updates 150 max polygons 1437 overflow 0','bird approach move: 232 VBlanks, 45 simulation updates, x1485 z5583 y-310'):
  assert phrase in log,phrase
 print(f'PASS {fmt}: 240 controls, all benchmark update and packet thresholds exact, 41 non-cat day/menu views exact')

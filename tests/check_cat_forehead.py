"""Independent authored forehead stripes and exact face-only GPU isolation."""
from pathlib import Path
import argparse,hashlib,re,subprocess,tempfile
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path);p.add_argument('marker',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v077/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--generator',type=Path,default=Path('tools/make_cat_face.py'))
p.add_argument('--source-frame',type=Path)
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(old)==set(new) and {k for k in old if old[k]!=new[k]}=={'cat_textures.h'}
pat=r'(static const uint16_t cat_face_tex\[4096\] __attribute__\(\(aligned\(4\)\)\)=\{)(.*?)(\};)'
def atlas(src):
 s=(src/'cat_textures.h').read_text();m=re.search(pat,s,re.S);assert m
 data=np.array([int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',m[2])],dtype='<u2').reshape((64,64))
 return s,m,data
s,m,o=atlas(a.source_baseline);t,n,v=atlas(a.source_current)
assert t[:n.start()]==s[:m.start()] and t[n.end():]==s[m.end():]
assert hashlib.sha256(o.tobytes()).hexdigest()=='82e432c66a727855045afe251903873c33e4beed278c38708c20b70b9818e8d6'
assert hashlib.sha256(v.tobytes()).hexdigest()=='ff039f2e74adf427e454157563742ba9d96f88bfd687af05208fb05639ef5c9a'
diff=o!=v;y,x=np.where(diff)
assert len(x)==651 and (x.min(),y.min(),x.max(),y.max())==(0,0,63,22)
assert set(zip(o[diff].tolist(),v[diff].tolist()))=={(0x466,0x8f9),(0x445,0x424),(0x469,0x424),(0x8f9,0x424),(0x445,0x8f9),(0x469,0x8f9),(0x466,0x6f9b)}
print('PASS exactly 651/4096 authored RGB555 face words change (rows 0–22); all other arrays, eye colors, geometry, UVs and game code retained')
# Reproduce entire checked-in atlas header from old header + new generator.
with tempfile.TemporaryDirectory() as td:
 d=Path(td);(d/'src').mkdir();(d/'src/cat_textures.h').write_text(s)
 subprocess.run(['python',str(a.generator.resolve())],cwd=d,check=True)
 assert (d/'src/cat_textures.h').read_text()==t
print('PASS independent face generator exactly reproduces current native atlas header')
# One face-only marker is valid for both old and new identical geometry.
d=a.marker.parent/'src';f=files(d)
assert set(f)==set(old) and {k for k in old if f[k]!=old[k]}=={'cat_textures.h'}
colors='\n'+'\n'.join(' '+','.join(['0x7c1f']*16)+',' for _ in range(256))+'\n'
assert (d/'cat_textures.h').read_text()==s[:m.start()]+m[1]+colors+m[3]+s[m.end():]==t[:n.start()]+n[1]+colors+n[3]+t[n.end():]
print('PASS native diagnostic differs only by opaque face texture marker; same geometry/UVs valid for both revisions')
def rgb(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def marker(im):
 r,g,b=im.transpose(2,0,1);return (r>=200)&(b>=200)&(g<=24)
def green(im):
 r,g,b=im.transpose(2,0,1);return (g>r*1.35)&(g>b*1.35)&(g>55)
# Flood-fill 8-connected dark pixels in a fixed local central forehead crop.
def dominant(im,box):
 x,y,X,Y=box;r,g,b=im[y:Y,x:X].transpose(2,0,1);mask=(r<80)&(g<55)&(b<55)
 cells=set(zip(*np.where(mask)));components=[]
 while cells:
  stack=[cells.pop()];c=[]
  while stack:
   yy,xx=stack.pop();c.append((yy,xx))
   for dy in (-1,0,1):
    for dx in (-1,0,1):
     v=(yy+dy,xx+dx)
     if v in cells:cells.remove(v);stack.append(v)
  components.append(c)
 c=max(components,key=len);ys,xs=zip(*c)
 return (len(c),max(xs)-min(xs)+1,max(ys)-min(ys)+1)
if a.source_frame:
 assert dominant(rgb(a.source_frame),(308,284,316,298))==(49,6,14)
print('SOURCE supplementary J37 frontal middle dark stroke: 49 pixels, 6x14 bbox, height/width 2.333 (local perspective-dependent shape, not global accuracy)')
prefixes={'catmodel':'CATMODEL ','catframe':'CATFRAME ','pondjump':'PONDJUMP ','pondjump-side':'PONDJUMP ','pondgems':'PONDGEMS ','pondcross':'PONDCROSS ','pondwalkoff':'PONDWALKOFF ','pondcap':'PONDCAP '}
def trace(p,pref):return [l for l in (p/'trace.log').read_text().splitlines() if l.startswith(pref)]
def normalized(rows):return [re.sub(r' polys \d+','',r) for r in rows]
def polys(rows):return [int(m.group(1)) for r in rows if (m:=re.search(r' polys (\d+)',r))]
total=0;totalchanges=0;totalviews=0
for mode,wanted in [('catmodel',8),('catframe',52),('pondjump',23),('pondjump-side',23),('pondgems',10),('pondcross',5),('pondwalkoff',10),('pondcap',12)]:
 for fmt in ('exe','cue'):
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}';d=a.marker/f'{mode}-exe'
  rr,ss,dd=[trace(z,prefixes[mode]) for z in (b,c,d)]
  assert normalized(rr)==normalized(ss)==normalized(dd),(mode,fmt)
  assert polys(rr)==polys(ss)==polys(dd),(mode,fmt)
  fs=sorted(b.glob('*.ppm'));assert len(fs)==wanted
  changed=0;pixels=0
  for f in fs:
   x,y,z=[rgb(t) for t in (f,c/f.name,d/f.name)]
   assert np.array_equal(y,rgb(a.capture_root/f'{mode}-{"cue" if fmt=="exe" else "exe"}'/f.name)),(mode,f.name)
   dif=(x!=y).any(2);u=marker(z)
   assert not (dif&~u).any(),(mode,fmt,f.name,int((dif&~u).sum()))
   assert np.array_equal(green(x),green(y)),(mode,fmt,f.name,'green pixels changed')
   changed+=int(dif.any());pixels+=int(dif.sum())
  print(f'PASS {fmt} {mode}: {wanted} views, {changed} changed, {pixels} changed pixels all in actual face mask; green pixels and all state/packet counts exact')
  if fmt=='exe':total+=wanted;totalchanges+=pixels;totalviews+=changed
print(f'PASS {total} matched poses per format ({totalviews} changed views, {totalchanges} visible changed pixels)')
for fmt in ('exe','cue'):
 b=a.baseline/f'catmodel-{fmt}/catmodel-4.ppm';c=a.capture_root/f'catmodel-{fmt}/catmodel-4.ppm'
 o=dominant(rgb(b),(158,132,165,141));n=dominant(rgb(c),(158,132,165,141))
 assert o==(19,5,5) and n==(14,3,7),(fmt,o,n)
 print(f'PASS {fmt}: central forehead stroke bbox {o[1:]} -> {n[1:]}, height/width 1.000 -> 2.333 (J37 reference 2.333; local shape only)')
for fmt in ('exe','cue'):
 total_exact=0
 for mode,wanted in [('horizon',26),('forestreplay',2),('menuatlas',14)]:
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}'
  fs=list(b.glob('*.ppm'));assert len(fs)==wanted
  for f in fs:
   x,y=rgb(f),rgb(c/f.name)
   if f.name=='matlas-cat.ppm':
    d=a.marker/'menuatlas-exe'
    assert trace(b,'MATLAS ')==trace(c,'MATLAS ')==trace(d,'MATLAS ')
    m=(x!=y).any(2);assert not (m&~marker(rgb(d/f.name))).any()
    print(f'PASS {fmt} menu route cat entry {m.sum()} changed face-only pixels')
   else:assert np.array_equal(x,y),(fmt,mode,f.name);total_exact+=1
 assert total_exact==41
 log=(a.capture_root/f'test-{fmt}.log').read_text()
 assert sum(x.startswith('PASS') for x in log.splitlines())==240
 for phrase in ('PASS C witch 600 VBlanks, updates 300 max polygons 1287 overflow 0','PASS C pond 600 VBlanks, updates 300 max polygons 934 overflow 0','PASS C daylight 600 VBlanks updates 150 max polygons 1437 overflow 0','bird approach move: 232 VBlanks, 45 simulation updates, x1485 z5583 y-310'):
  assert phrase in log,phrase
 print(f'PASS {fmt}: 240 controls, all benchmark update and packet thresholds exact, 41 non-cat day/menu views exact')

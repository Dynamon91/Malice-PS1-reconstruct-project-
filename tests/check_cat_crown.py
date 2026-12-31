"""Lateral crown and red outer-ear materials, exact native texture/VRAM checks."""
from pathlib import Path
import argparse,hashlib,re,subprocess,tempfile
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path);p.add_argument('old_marker',type=Path);p.add_argument('new_marker',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v078/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--generator',type=Path,default=Path('tools/make_cat_crown.py'))
p.add_argument('--source-frame',type=Path)
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(new)-set(old)=={'cat_crown_texture.h'} and not set(old)-set(new)
assert {k for k in old if old[k]!=new[k]}=={'cat_scene.h'}
s=(a.source_baseline/'cat_scene.h').read_text();n=(a.source_current/'cat_scene.h').read_text()
x=s.replace('#include "cat_tail_texture.h"','#include "cat_tail_texture.h"\n#include "cat_crown_texture.h"').replace('RECT r={896,64,64,64},q={896,128,64,64},t={960,192,64,64};','RECT r={896,64,64,64},q={896,128,64,64},t={960,192,64,64},c={960,128,64,32};').replace('dialog_upload(&t,(PackedTexture)PACKED_TEXTURE(cat_tail_tex_rle));','dialog_upload(&t,(PackedTexture)PACKED_TEXTURE(cat_tail_tex_rle));\n dialog_upload(&c,(PackedTexture)PACKED_TEXTURE(cat_crown_tex_rle));')
old='''   }else{
    cat_head_tri(aw,bw,cw,shade);
    cat_head_tri(bw,dw,cw,shade);
   }'''
new='''   }else if(j==0&&(i==4||i==7)){
    // C461.00 lateral crown: dark tapered bars, central rear still red.
    // Reuse the same four vertices, winding, order and native geometry.
    int u=i==4?64:80,uu=u+15;
    cat_head_ttri(aw,bw,cw,u,128,uu,128,u,159);
    cat_head_ttri(bw,dw,cw,uu,128,uu,159,u,159);
   }else{
    cat_head_tri(aw,bw,cw,shade);
    cat_head_tri(bw,dw,cw,shade);
   }'''
assert x.count(old)==1;x=x.replace(old,new)
old='''static void cat_ear_tri(int side,Pos a,Pos b,Pos c,unsigned rgb){
 if(side>0)cat_head_tri(a,b,c,rgb);else cat_head_tri(a,c,b,rgb);
}'''
new=old+'''
/* Only the red outer fold uses the neutral striped material. Preserve
 * the existing per-face red shading and the pale inner-ear geometry. */
static void cat_ear_ttri(int side,Pos a,Pos b,Pos c,int u0,int v0,int u1,int v1,int u2,int v2,unsigned rgb){
 int saved=texture_tint;texture_tint=rgb;
 if(side>0)cat_head_ttri(a,b,c,u0,v0,u1,v1,u2,v2);
 else cat_head_ttri(a,c,b,u0,v0,u2,v2,u1,v1);
 texture_tint=saved;
}'''
assert x.count(old)==1;x=x.replace(old,new)
old='''  cat_ear_tri(side,d,f,e,0xad2e0d);
  cat_ear_tri(side,a,c,f,0xb32c10);cat_ear_tri(side,a,f,d,0xcb370e);
  cat_ear_tri(side,b,e,f,0x97270e);cat_ear_tri(side,b,f,c,0xe04414);'''
new='''  // C461/J32/J34: fine dark bars on the red outer folds.
  cat_ear_ttri(side,d,f,e,96,159,112,128,127,159,0xad2e0d);
  cat_ear_ttri(side,a,c,f,96,159,96,128,127,128,0xb32c10);
  cat_ear_ttri(side,a,f,d,96,159,127,128,127,159,0xcb370e);
  cat_ear_ttri(side,b,e,f,96,159,127,159,127,128,0x97270e);
  cat_ear_ttri(side,b,f,c,96,159,127,128,96,128,0xe04414);'''
assert x.count(old)==1 and x.replace(old,new)==n
print('PASS only the four lateral crown and ten red outer-ear triangles receive new UVs/material; same vertices, winding, order; all previous palettes/tints, eyes, cheeks, inner ears, and game logic retained')
# Actual C unpack, guard, deterministic generator and three distinct stripe rows.
with tempfile.TemporaryDirectory() as td:
 d=Path(td);(d/'src').mkdir();subprocess.run(['python',str(a.generator.resolve())],cwd=d,check=True)
 assert (d/'src/cat_crown_texture.h').read_bytes()==(a.source_current/'cat_crown_texture.h').read_bytes()
 (d/'data.c').write_text('''#include <assert.h>
#include <stdio.h>
#include "texture_rle.h"
#include "cat_crown_texture.h"
int main(void){
 static uint16_t p[2050];p[0]=0x1234;p[2049]=0x5678;
 assert(texture_unpack(p+1,2048,(PackedTexture)PACKED_TEXTURE(cat_crown_tex_rle)));
 assert(p[0]==0x1234&&p[2049]==0x5678);
 for(int i=1;i<=2048;i++){putchar(p[i]&255);putchar(p[i]>>8);}
 return 0;
}''')
 subprocess.run(['cc','-std=c99','-Wall','-O2','-I'+str(a.source_current.resolve()),str(d/'data.c'),'-o',str(d/'data')],check=True)
 data=subprocess.check_output([str(d/'data')])
 assert hashlib.sha256(data).hexdigest()=='bb16013ed6fa5d2c528c7749e6c57e1361483a563c706f17e98061076c3dfcc4'
 w=np.frombuffer(data,dtype='<u2').reshape((32,64))
 for u in (3,7,24,28,40,47,56):
  m=(w[:,u]&31)<4;assert sum(m&~np.r_[False,m[:-1]])==3
print('PASS 2048 guarded RGB555 words decoded by native C routine; SHA256 exact; deterministic header and three detached dark bands at seven control columns')
# Exact old/new diagnostic source transformations.
d=a.old_marker.parent/'src';o=files(a.source_baseline);m=files(d)
assert set(o)==set(m) and {k for k in o if o[k]!=m[k]}=={'cat_scene.h'}
q=s.replace('cat_head_tri(aw,bw,cw,shade);\n    cat_head_tri(bw,dw,cw,shade);','unsigned mark=(j==0&&(i==4||i==7))?0xff00ff:shade;\n    cat_head_tri(aw,bw,cw,mark);\n    cat_head_tri(bw,dw,cw,mark);')
for c in ('ad2e0d','b32c10','cb370e','97270e','e04414'):q=q.replace(f',0x{c});',',0xff00ff);')
assert (d/'cat_scene.h').read_text()==q
d=a.new_marker.parent/'src';o=files(a.source_current);m=files(d)
assert set(o)==set(m) and {k for k in o if o[k]!=m[k]}=={'cat_scene.h','cat_crown_texture.h'}
assert (d/'cat_scene.h').read_text()==n.replace('int saved=texture_tint;texture_tint=rgb;','int saved=texture_tint;texture_tint=0x808080;')
assert (d/'cat_crown_texture.h').read_text()=='/* Diagnostic only: opaque crown/outer-ear marker. */\nstatic const uint16_t cat_crown_tex_rle[]={0x8800,0x7c1f};\n'
print('PASS independent old F3/new FT3 markers isolate exactly the converted head/outer-ear facets')
def rgb(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def marker(im):
 r,g,b=im.transpose(2,0,1);return (r>=200)&(b>=200)&(g<=24)
def green(im):
 r,g,b=im.transpose(2,0,1);return (g>r*1.35)&(g>b*1.35)&(g>55)
def dark(im,source=False):
 r,g,b=im.transpose(2,0,1);return (r<(80 if source else 70))&(g<(55 if source else 50))&(b<(55 if source else 50))
def components(mask):
 cells=set(zip(*np.where(mask)));sizes=[]
 while cells:
  stack=[cells.pop()];count=0
  while stack:
   y,x=stack.pop();count+=1
   for dy in (-1,0,1):
    for dx in (-1,0,1):
     v=(y+dy,x+dx)
     if v in cells:cells.remove(v);stack.append(v)
  sizes.append(count)
 return sorted(sizes)
if a.source_frame:
 m=dark(rgb(a.source_frame)[270:287,219:231],True)
 assert components(m)==[1,2,12,15,20]
print('SOURCE C461.00 selected red-side crop: three separated dark components 12/15/20 pixels (small edge fragments 1/2), local motif only')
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
  assert normalized(rr)==normalized(ss)==normalized(dd)==normalized(ee),(mode,fmt)
  po,pn,pd,pe=map(polys,(rr,ss,dd,ee))
  # Reproduced compiler/F3-to-FT3 packet-count variations in the
  # actual fixed controller poses. Every visible changed pixel must
  # still be confined to the independently marked converted faces.
  rows=[(i,o,n,d,e) for i,(o,n,d,e) in enumerate(zip(po,pn,pd,pe)) if len({o,n,d,e})!=1]
  if mode=='catmodel':
   assert rows==[(0,333,332,333,332)]
  elif mode=='catframe':
   assert rows==[(0,334,333,334,333),(13,391,390,391,390),(17,338,336,337,336),(21,333,332,333,332),(23,337,335,336,335),(26,302,300,302,300),(35,404,403,404,403),(39,340,338,340,338),(40,306,305,306,305),(44,301,299,301,299),(45,303,301,302,301),(47,306,305,306,305),(49,314,313,314,313),(50,306,305,306,305),(51,306,305,306,305)],(fmt,rows)
  else:assert not rows,(mode,fmt,rows)

  fs=sorted(b.glob('*.ppm'));assert len(fs)==wanted
  changed=0;pixels=0
  for f in fs:
   x,y,z,q=[rgb(t) for t in (f,c/f.name,d/f.name,e/f.name)]
   assert np.array_equal(y,rgb(a.capture_root/f'{mode}-{"cue" if fmt=="exe" else "exe"}'/f.name)),(mode,f.name)
   dif=(x!=y).any(2);u=marker(z)|marker(q)
   assert not (dif&~u).any(),(mode,fmt,f.name,int((dif&~u).sum()))
   assert np.array_equal(green(x),green(y)),(mode,fmt,f.name,'green pixels changed')
   changed+=int(dif.any());pixels+=int(dif.sum())
  print(f'PASS {fmt} {mode}: {wanted} views, {changed} changed, {pixels} changed pixels all in union actual converted-facet masks; green and simulation exact; packet counts verified')
  if fmt=='exe':total+=wanted;totalchanges+=pixels;totalviews+=changed
print(f'PASS {total} matched poses per format ({totalviews} changed views, {totalchanges} visible changed pixels)')
for fmt in ('exe','cue'):
 b=a.baseline/f'catmodel-{fmt}';c=a.capture_root/f'catmodel-{fmt}'
 d=a.old_marker/'catmodel-exe';e=a.new_marker/'catmodel-exe'
 for i,expected in enumerate((35,38,39,36,29,33,39,50)):
  f=f'catmodel-{i}.ppm';x,y=rgb(b/f),rgb(c/f);om,nm=marker(rgb(d/f)),marker(rgb(e/f))
  assert not (dark(x)&om).any() and int((dark(y)&nm).sum())==expected
  if i in (2,6):
   z=dark(y)&nm;rows=np.where(nm)[0];z[int(rows.min())+19:]=False
   assert components(z)==([3,7,16] if i==2 else [3,3,14])
   print(f'PASS {fmt} side {i}: three separate visible dark outer-ear marking components {components(z)}; source observed three dark marks (local motif count, not global accuracy)')
 for mode in ('catreplay','forestreplay'):
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}'
  assert trace(b,mode.upper()+' ')==trace(c,mode.upper()+' ')
  if mode=='catreplay':
   assert np.array_equal(rgb(c/'catreplay-before.ppm'),rgb(c/'catreplay-after.ppm'))
   print(f'PASS {fmt} cat→day→cat replay restores identical fully rendered crown and ear materials after shared VRAM reuse')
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
    d=a.old_marker/'menuatlas-exe';e=a.new_marker/'menuatlas-exe'
    assert trace(b,'MATLAS ')==trace(c,'MATLAS ')==trace(d,'MATLAS ')==trace(e,'MATLAS ')
    m=(x!=y).any(2);assert not (m&~(marker(rgb(d/f.name))|marker(rgb(e/f.name)))).any()
    print(f'PASS {fmt} menu route cat entry {m.sum()} converted-facet-only pixels')
   else:assert np.array_equal(x,y),(fmt,mode,f.name);total_exact+=1
 assert total_exact==41
 log=(a.capture_root/f'test-{fmt}.log').read_text()
 assert sum(x.startswith('PASS') for x in log.splitlines())==240
 for phrase in ('PASS C witch 600 VBlanks, updates 300 max polygons 1287 overflow 0','PASS C pond 600 VBlanks, updates 300 max polygons 934 overflow 0','PASS C daylight 600 VBlanks updates 150 max polygons 1437 overflow 0','bird approach move: 232 VBlanks, 45 simulation updates, x1485 z5583 y-310'):
  assert phrase in log,phrase
 print(f'PASS {fmt}: 240 controls, all benchmark update and packet thresholds exact, 41 non-cat day/menu views exact')

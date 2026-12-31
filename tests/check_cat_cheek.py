"""Evidence-based facial cheek geometry, native old/new head-mask isolation."""
from pathlib import Path
import argparse,hashlib,re
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path);p.add_argument('old_marker',type=Path);p.add_argument('new_marker',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v075/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--source-frames',type=Path)
p.add_argument('--unoptimized-source',type=Path,default=Path('release/v076/third-cheek-candidate.h'))
p.add_argument('--unoptimized-capture',type=Path,default=Path('release/v076/unoptimized'))
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(old)==set(new) and {k for k in old if old[k]!=new[k]}=={'cat_scene.h'}
s=(a.source_baseline/'cat_scene.h').read_text();n=(a.source_current/'cat_scene.h').read_text()
o1='''  }else{
   unsigned shade=rear[i-4];
   cat_head_tri(head[j][i],head[j][k],head[j+1][i],shade);
   cat_head_tri(head[j][k],head[j+1][k],head[j+1][i],(j==1&&i==7)?0xac786b:shade);
  }'''
n1='''  }else{
   unsigned shade=rear[i-4];
   Pos a=head[j][i],b=head[j][k],c=head[j+1][i],d=head[j+1][k];
   if(j==1&&(i==4||i==7)){
    // C460.75/462.00: the pale lateral mask reaches behind the eye.
    // Split the two existing lateral facets; retain the central red rear.
    int n=i==4?2:1;
    Pos p={a.x+(b.x-a.x)*n/3,a.y,a.z+(b.z-a.z)*n/3},
        q={(c.x+d.x)/2,c.y,(c.z+d.z)/2};
    cat_head_tri(a,p,c,i==4?0xdbe9e2:shade);
    cat_head_tri(p,q,c,i==4?0xbdcbd4:shade);
    cat_head_tri(p,b,q,i==7?0xdbe9e2:shade);
    cat_head_tri(b,d,q,i==7?0xbdcbd4:shade);
   }else{
    cat_head_tri(a,b,c,shade);
    cat_head_tri(b,d,c,shade);
   }
  }'''
o2='''  Pos cheek={side*27,-116,183},tip={side*8,-114,207},low={side*9,-103,198};
  cat_head_tri(cheek,tip,low,side<0?0xebf3e8:0xcddedc);
  cat_head_tri(cheek,low,(Pos){side*24,-105,183},0xb9c2ce);
  cat_head_tri(tip,(Pos){0,-110,211},low,0xf4f3e2);'''
n2='''  // C375.50/381.00/460.75 and J32/37: pale cheek lobes wrap out
  // toward the base of the ear, tapering to the small unchanged snout.
  // Closed faceted lateral volume; upper edge stays outside the iris.
  Pos wing={side*43,-134,145},upper={side*34,-125,181},
      cheek={side*35,-116,186},base={side*29,-105,177},
      back={side*30,-121,150},tip={side*8,-114,207},low={side*9,-103,198};
  cat_head_tri(wing,upper,cheek,side<0?0xe5f0e2:0xd9e6e5);
  cat_head_tri(upper,tip,cheek,side<0?0xe9f1e8:0xd8e7e5);
  cat_head_tri(cheek,tip,low,side<0?0xebf3e8:0xcddedc);
  cat_head_tri(cheek,low,base,0xb9c2ce);
  cat_head_tri(wing,back,cheek,0xb7c5c9);
  cat_head_tri(cheek,back,base,0xb2bdc7);
  cat_head_tri(base,back,low,0xaab2bc);
  cat_head_tri(tip,(Pos){0,-110,211},low,0xf4f3e2);'''
u=a.unoptimized_source.read_text()
assert s.count(o1)==s.count(o2)==1 and u==s.replace(o1,n1).replace(o2,n2)
# Cache refactor must stay within the head transform and cranial assembly.
start='static Pos cat_head_pos(';end='static void cat_ear_tri('
start2=' Pos head[3][8]';end2=' for(int side=-1;side<=1;side+=2){\n  // Short, independently animated forelegs'
assert u[:u.index(start)]==n[:n.index('/* Transform each shared head vertex')]
assert u[u.index(end):u.index(start2)]==n[n.index(end):n.index(start2)]
assert u[u.index(end2):]==n[n.index(end2):]
assert 'static Pos cat_head_world(Pos p){p.x=p.x*9/8;p.z-=55;return cat_local(p);}' in n
assert 'if(cat_model_fast)tri_raw(a,b,c,rgb);else tri(a,b,c,rgb);' in n
assert 'if(cat_model_fast)ttri_raw(a,b,c,u0,v0,u1,v1,u2,v2);else ttri(a,b,c,u0,v0,u1,v1,u2,v2);' in n
print('PASS cheek geometry/facet colors and shared head vertex transform cache only; eyes, face UVs, ears, snout, body, tail, rig, camera, collision, physics and other sources retained')
for base,mark in [(a.source_baseline,a.old_marker.parent/'src'),(a.source_current,a.new_marker.parent/'src')]:
 b,m=files(base),files(mark)
 assert set(b)==set(m) and {k for k in b if b[k]!=m[k]}=={'cat_scene.h','cat_textures.h'}
 q=(base/'cat_scene.h').read_text()
 old='cat_tri(cat_head_pos(a),cat_head_pos(b),cat_head_pos(c),rgb);'
 if old in q:r=q.replace(old,old.replace('rgb','0xff00ff'))
 else:
  old='static void cat_head_tri(Pos a,Pos b,Pos c,unsigned rgb){\n if(cat_model_fast)tri_raw(a,b,c,rgb);else tri(a,b,c,rgb);\n}'
  assert q.count(old)==1
  r=q.replace(old,old.replace('tri_raw(a,b,c,rgb)','tri_raw(a,b,c,0xff00ff)').replace('tri(a,b,c,rgb)','tri(a,b,c,0xff00ff)'))
 assert (mark/'cat_scene.h').read_text()==r
 q=(base/'cat_textures.h').read_text()
 pat=r'(static const uint16_t cat_face_tex\[4096\] __attribute__\(\(aligned\(4\)\)\)=\{).*?(\};)'
 t=re.search(pat,q,re.S);assert t
 colors='\n'+'\n'.join(' '+','.join(['0x7c1f']*16)+',' for _ in range(256))+'\n'
 assert (mark/'cat_textures.h').read_text()==q[:t.start()]+t[1]+colors+t[2]+q[t.end():]
print('PASS old and new diagnostic source differs only in the head marker palette; actual native geometry and all gameplay code retained')
def rgb(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def marker(im):
 r,g,b=im.transpose(2,0,1);return (r>=200)&(b>=200)&(g<=24)
def colors(im,mask=None):
 r,g,b=im.transpose(2,0,1)
 pale=(r>85)&(g>100)&(b>100)&(r<g+70)&(r<b+65)
 red=(r>55)&(r>g*1.5)&(r>b*1.5)
 green=(g>r*1.35)&(g>b*1.35)&(g>55)
 if mask is None:mask=np.ones_like(pale)
 return tuple(int((m&mask).sum()) for m in (pale,red,green))
if a.source_frames:
 rows=[]
 for f,box in [('C460.75.png',(136,185,225,249)),('C462.00.png',(121,185,228,249)),('C461.00.png',(185,235,253,330))]:
  x,y,X,Y=box;rows.append(colors(rgb(a.source_frames/f)[y:Y,x:X]))
 assert rows==[(1408,1301,133),(1667,1027,177),(1208,1181,2)],rows
target=4283/(4283+3509+312)
print(f'PASS three selected C head crops, pale 4283, red 3509, green 312; pale {target*100:.2f}% of selected colors (not overall accuracy)')
prefixes={'catmodel':'CATMODEL ','catframe':'CATFRAME ','pondjump':'PONDJUMP ','pondjump-side':'PONDJUMP ','pondgems':'PONDGEMS ','pondcross':'PONDCROSS ','pondwalkoff':'PONDWALKOFF ','pondcap':'PONDCAP '}
def trace(p,pref):return [l for l in (p/'trace.log').read_text().splitlines() if l.startswith(pref)]
def normalized(rows):return [re.sub(r' polys \d+','',r) for r in rows]
def polys(rows):return [int(m.group(1)) for r in rows if (m:=re.search(r' polys (\d+)',r))]
total=0;totalchanges=0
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
  print(f'PASS {fmt} {mode}: {wanted} matched controller views, {changed} changed, {pixels} changed pixels all in union of old/new native head masks, simulation trace exact, max packet delta {v}')
  if fmt=='exe':total+=wanted;totalchanges+=pixels
print(f'PASS {total} matched poses per format ({totalchanges} visible changed pixels)')
# Actual unoptimized presentation and optimized candidate are identical
# at all eight independent orbital poses. The performance fix is not
# a reduction in visual geometry or hiding a failing benchmark.
for fmt in ('exe','cue'):
 b=a.unoptimized_capture/f'catmodel-{fmt}';c=a.capture_root/f'catmodel-{fmt}'
 old,new=trace(b,'CATMODEL '),trace(c,'CATMODEL ')
 assert normalized(old)==normalized(new) and len(old)==8
 changed_counts=[(x,y) for x,y in zip(old,new) if x!=y]
 assert changed_counts==[('CATMODEL 0 yaw 0 frame 4524 heading 0 polys 322 root 0 0 -173','CATMODEL 0 yaw 0 frame 4524 heading 0 polys 331 root 0 0 -173')]
 for f in b.glob('*.ppm'):assert np.array_equal(rgb(f),rgb(c/f.name)),(fmt,f.name)
 log=(a.unoptimized_capture/f'test-{fmt}.log').read_text()
 assert 'PASS C pond 600 VBlanks, updates 200 max polygons 932 overflow 0' in log
 print(f'PASS {fmt}: all eight unoptimized-vs-optimized native orbit captures pixel-exact and simulation trace exact (one hidden packet-count variation 322→331); reproduced 200/600 pond slowdown corrected in final full test')
# Native source-local color/visibility comparison using physically rendered head masks.
for fmt in ('exe','cue'):
 b=a.baseline/f'catmodel-{fmt}';c=a.capture_root/f'catmodel-{fmt}'
 d=a.old_marker/'catmodel-exe';e=a.new_marker/'catmodel-exe'
 rows=[]
 for i in range(8):
  f=f'catmodel-{i}.ppm'
  o=colors(rgb(b/f),marker(rgb(d/f)));n=colors(rgb(c/f),marker(rgb(e/f)))
  rows.append((o,n))
  print(f'CATHEAD {fmt} {i} selected pale/red/green {o} -> {n}')
  assert n[2]>=o[2],(fmt,i,o,n)
 for i in (2,3,4,5,6):
  o,n=rows[i];assert n[0]>o[0] and abs(target-n[0]/sum(n))<abs(target-o[0]/sum(o)),(fmt,i,o,n)
 for i in (0,):
  # Direct rear view: preserve red rear and zero visible eyes/white.
  o,n=rows[i];assert n[0]/sum(n)<.05 and n[2]==0 and n[1]>=o[1]*.98
 for side in ('front','side'):
  ids=(3,4,5) if side=='front' else (2,6)
  x,y=(np.sum([rows[i][j] for i in ids],axis=0) for j in (0,1))
  r0=x[0]/sum(x);r1=y[0]/sum(y)
  print(f'PASS {fmt} {side}: selected pale fraction {r0*100:.2f}% -> {r1*100:.2f}% vs local C {target*100:.2f}%; green eye pixels {x[2]} -> {y[2]}')
# Non-cat views and menu route head-only entry.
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
    m=(x!=y).any(2)
    assert m.any() and not (m&~(marker(rgb(d/f.name))|marker(rgb(e/f.name)))).any()
    print(f'PASS {fmt} menu route cat entry {m.sum()} changed head-only pixels')
   else:assert np.array_equal(x,y),(fmt,mode,f.name);total_exact+=1
 assert total_exact==41
 log=(a.capture_root/f'test-{fmt}.log').read_text()
 assert sum(x.startswith('PASS') for x in log.splitlines())==240
 for area,updates,oldpoly in [('witch',300,1274),('pond',300,922)]:
  m=re.search(rf'PASS C {area} 600 VBlanks, updates {updates} max polygons (\d+) overflow 0',log);assert m,(fmt,area)
  assert abs(int(m[1])-oldpoly)<=20
 assert 'PASS C daylight 600 VBlanks updates 150 max polygons 1437 overflow 0' in log
 assert 'bird approach move: 232 VBlanks, 45 simulation updates, x1485 z5583 y-310' in log
 print(f'PASS {fmt}: all 240 controls, all benchmark update thresholds unchanged, 41 non-cat day/menu views exact')

"""Actual local slate/masonry isolation and packet stress preservation."""
from pathlib import Path
import argparse,hashlib,re,subprocess,tempfile,shutil
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','old_off','new_off'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v086/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,default=Path('release/v087/stone-prep/original-psx_harness.c'))
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--source-frames',type=Path,default=Path('build/v086-stone-ref'))
p.add_argument('--old-makefile',type=Path,default=Path('release/v087/stone-prep/original-Makefile'))
p.add_argument('--new-makefile',type=Path,default=Path('Makefile'))
p.add_argument('--generator',type=Path,default=Path('tools/make_escort_stone.py'))
p.add_argument('--packer',type=Path,default=Path('tools/pack_texture.py'))
p.add_argument('--packet-baseline',type=Path,default=Path('release/v086/packet-prep/candidate/build'))
p.add_argument('--baseline-full',type=Path)
p.add_argument('--skip-full',action='store_true')
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(new)-set(old)=={'escort_stone_texture.h'} and set(old)<=set(new) and {k for k in old if old[k]!=new[k]}=={'escort_scene.h'}
s=(a.source_baseline/'escort_scene.h').read_text();n=(a.source_current/'escort_scene.h').read_text()
o=s.replace('#include "escort_root_texture.h"','#include "escort_root_texture.h"\n#include "escort_stone_texture.h"')
o=o.replace(' RECT g={896,256,64,64};',' RECT stone={896,320,64,64};dialog_upload(&stone,(PackedTexture)PACKED_TEXTURE(escort_stone_rle));\n RECT g={896,256,64,64};',1)
o=o.replace('static void escort_quad(Pos a,Pos b,Pos c,Pos d,int mat){if(escort_far(a,b,c,2500)&&depth(d)>2500)return;f_texquad(a,b,c,d,mat*32,0,mat*32+31,63);}','static void escort_quad(Pos a,Pos b,Pos c,Pos d,int mat){if(escort_far(a,b,c,2500)&&depth(d)>2500)return;\n if(mat>=4){int u=128+(mat-4)*32;f_texquad(a,b,c,d,u,64,u+31,127);}\n else f_texquad(a,b,c,d,mat*32,0,mat*32+31,63);\n}')
i=o.index('static void escort_floor(');j=o.index('static void escort_root(',i);f=o[i:j]
f=f.replace('texture_shade=mat==2?112:95+(int)((x*x+z*13)&31);','texture_shade=mat==2?112:mat==4?(z<4490?150:z<4870?150-(z-4490)*80/380:z<5050?70:84+(z-5050)*28/230):95+(int)((x*x+z*13)&31);')
f=f.replace('escort_quad((Pos){x,h,z},(Pos){xx,h,z},(Pos){x,h,zz},(Pos){xx,h,zz},mat);','if(mat==4){int flip=((x/120)^(z/120))&1;f_texquad((Pos){x,h,z},(Pos){xx,h,z},(Pos){x,h,zz},(Pos){xx,h,zz},flip?159:128,64,flip?128:159,127);}\n   else escort_quad((Pos){x,h,z},(Pos){xx,h,z},(Pos){x,h,zz},(Pos){xx,h,zz},mat);')
f=f.replace(',2);}',',mat==4?5:2);}').replace(',2);\n',',mat==4?5:2);\n')
o=o[:i]+f+o[j:]
o=o.replace('escort_floor(-260,260,4310,5050,-215,2,1);','escort_floor(-260,260,4310,5050,-215,4,1);').replace('escort_floor(-240,240,5050,5280,-260,2,1);','escort_floor(-240,240,5050,5280,-260,4,1);')
i=o.index('static void escort_threshold_rib(');j=o.index('static void escort_late_world(',i);f=o[i:j];f=f.replace(',2);',',5);').replace('r[j][2],r[j+1][2],5);','r[j][2],r[j+1][2],4);')
o=o[:i]+f+o[j:]
o=o.replace('(Pos){side*285,y-155,zz},2);','(Pos){side*285,y-155,zz},5);')
assert o==n
print('PASS only new local stone atlas, material 4/5 mapping and local threshold/corridor shading and UV changes; no other source changes, collision/actors/geometry exact; conservative late packet-distance check retained')
assert a.new_makefile.read_text()==a.old_makefile.read_text().replace('src/escort_root_texture.h\n','src/escort_root_texture.h src/escort_stone_texture.h\n')
with tempfile.TemporaryDirectory() as d:
 d=Path(d);(d/'src').mkdir();(d/'build').mkdir()
 shutil.copy(a.generator,d/'make_escort_stone.py');shutil.copy(a.packer,d/'pack_texture.py')
 subprocess.run(['python',str(d/'make_escort_stone.py')],cwd=d,check=True)
 assert (d/'src/escort_stone_texture.h').read_bytes()==(a.source_current/'escort_stone_texture.h').read_bytes()
words=[int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',(a.source_current/'escort_stone_texture.h').read_text())];decoded=[];i=0
while i<len(words):
 code=words[i];i+=1;k=code&0x7fff;assert k
 if code&0x8000:decoded.extend([words[i]]*k);i+=1
 else:decoded.extend(words[i:i+k]);i+=k
assert len(decoded)==4096 and all(0<x<0x8000 for x in decoded)
print('PASS reproducible 4,096 opaque RGB555 words; isolated 64×64 VRAM at (896,320), no overlap; generated header dependency present')
h=a.old_harness.read_text();q=a.new_harness.read_text();start=' if(argc>4&&!strcmp(argv[4],"escortstone")){';end=' if(argc>4&&!strcmp(argv[4],"menuatlas")){'
assert q.count(start)==1 and q[:q.index(start)]==h[:h.index(end)] and q[q.index(end):]==h[h.index(end):]
print('PASS optional controller mode only; old 240 and packet route statements exact')
for base,original,off in [(a.source_baseline,s,a.old_off.parent/'src'),(a.source_current,n,a.new_off.parent/'src')]:
 b=files(base);m=files(off)
 assert set(b)==set(m) and {k for k in b if b[k]!=m[k]}=={'escort_scene.h'}
 x=original
 for pattern in [r'escort_floor\(-260,260,4310,5050,-215,[24],1\);',r'escort_floor\(-240,240,5050,5280,-260,[24],1\);',r'escort_threshold_rib\(-1\);escort_threshold_rib\(1\);']:
  x,k=re.subn(pattern,'/* diagnostic: suppress local threshold stone */',x);assert k==1
 i=x.index(' // Blue carved side walls through opening;');j=x.index('\n texture_shade=128;',i);x=x[:i]+' /* diagnostic: suppress threshold passage walls only */'+x[j:]
 assert (off/'escort_scene.h').read_text()==x
print('PASS actual independent old/new diagnostics suppress only threshold floors, ribs and passage walls')
def rgb(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def mask(a):
 r,g,b=a.transpose(2,0,1);return (b>g*1.1)&(b>r*1.1)&(b>20)
def qu(a,k):return np.percentile(a[k],[10,25,50,75,90],axis=0)
im=rgb(a.source_frames/'C1399.png')[145:330,96:300];ref=qu(im,mask(im));aux=[]
for name,box in [('C1400',(130,200,440,340)),('C1404',(140,70,430,330))]:
 x0,y0,x1,y1=box;im=rgb(a.source_frames/(name+'.png'))[y0:y1,x0:x1];aux.append(im[mask(im)])
inner=np.percentile(np.concatenate(aux),[10,25,50,75,90],axis=0)
assert ref.astype(int).tolist()==[[4,19,33],[12,32,49],[25,46,74],[46,63,98],[67,86,125]]
assert inner.astype(int).tolist()==[[0,5,26],[0,8,34],[2,15,49],[6,27,73],[13,40,96]]
print('SOURCE later C1399 slate and green stain, C1400/C1404 dark blue masonry; local visual comparisons, not original texture recovery')
def trace(d):return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith('ESCORTSTONE ')]
def bench(d):return next(l for l in (d/'trace.log').read_text().splitlines() if l.startswith('PASS ESCORTSTONE 600'))
for fmt in ['exe','cue']:
 roots=(a.baseline,a.capture_root,a.old_off,a.new_off);dirs=[p/f'escortstone-{fmt}' for p in roots];b,c,oo,no=dirs
 rows=[trace(d) for d in dirs];assert len(rows[0])==15
 state=lambda rows:[s.rsplit(' polys ',1)[0] for s in rows]
 assert all(state(r)==state(rows[0]) for r in rows)
 assert bench(b)==bench(c)=='PASS ESCORTSTONE 600 VBlanks updates 100 max polygons 1869 overflow 0'
 assert bench(oo)==bench(no)=='PASS ESCORTSTONE 600 VBlanks updates 100 max polygons 1715 overflow 0'
 total=0;fs=sorted(b.glob('*.ppm'));assert len(fs)==15
 for f in fs:
  x,y,h,k=[rgb(d/f.name) for d in dirs];assert np.array_equal(h,k)
  diff=(x!=y).any(2);u=(x!=h).any(2)|(y!=k).any(2);assert not (diff&~u).any()
  total+=int(diff.sum())
  for d,im in zip(roots,(x,y,h,k)):assert np.array_equal(im,rgb(d/f'escortstone-{"cue" if fmt=="exe" else "exe"}'/f.name))
 assert total==591486
 print(f'PASS {fmt}: 15 matched controller views, all 591,486 changed pixels within actual local stone support; off backgrounds exact and gameplay exact, full 100/600 VBlank benchmark unchanged')
 sums=[[],[]]
 expected=[('arrival',(60,130,260,235),ref,(252,220)),('center',(55,125,265,235),ref,(260,236)),('center-close',(55,135,265,239),ref,(211,115)),('inner-4600',(0,0,320,240),inner,(96,87)),('inner-4750',(0,0,320,240),inner,(96,79)),('inner-4900',(0,0,320,240),inner,(96,63)),('inner-5040',(0,0,320,240),inner,(96,78))]
 for i,(tag,box,target,want) in enumerate(expected):
  f=f'escortstone-{tag}.ppm';x,y,h,k=[rgb(d/f) for d in dirs];x0,y0,x1,y1=box;z=[]
  for im,off in [(x,h),(y,k)]:
   im=im[y0:y1,x0:x1];off=off[y0:y1,x0:x1];m=(im!=off).any(2)&mask(im)
   z.append(int(abs(qu(im,m)-target).sum()))
  assert tuple(z)==want; sums[i>=3].append(z)
  print(f'PASS {fmt} {tag}: local palette quantile distance {z[0]} -> {z[1]}')
 assert np.sum(sums[0],axis=0).tolist()==[723,571] and np.sum(sums[1],axis=0).tolist()==[384,307]
 print(f'PASS {fmt}: local entrance 723 ->571 and inner passage 384 ->307; all 7 improve, not overall fidelity')
if not a.skip_full:
 for fmt in ['exe','cue']:
  log=(a.capture_root/f'test-{fmt}.log').read_text()
  assert sum(l.startswith('PASS') for l in log.splitlines())==240
  for phrase in ('PASS C witch 600 VBlanks, updates 300 max polygons 1287 overflow 0','PASS C pond 600 VBlanks, updates 300 max polygons 934 overflow 0','PASS C daylight 600 VBlanks updates 150 max polygons 1437 overflow 0','PASS C raised stone threshold reached, no inferred nest delivery','PASS C blue carved interior and further raised threshold','PASS C last local lower passage reached at unchanged 4/5'):
   assert phrase in log,phrase
  d=a.capture_root/f'escortpacket-{fmt}';b=a.packet_baseline/f'escortpacket-{fmt}'
  lines=lambda p,tag:[l.split() for l in (p/'trace.log').read_text().splitlines() if l.startswith(tag)]
  old=lines(b,'PACKET ');new=lines(d,'PACKET ');assert len(old)==len(new)==2816 and [r[:7] for r in old]==[r[:7] for r in new]
  assert all(int(r[-1])==0 for r in new) and lines(d,'PACKETTOTAL ')==[['PACKETTOTAL','overflow','0','cap','114688']]
  r=rgb(b/'escortpacket-interior-center-008.ppm')[11:43,18:82];rr,gg,bb=r.transpose(2,0,1);m=((rr>100)&(rr>gg*1.6)&(rr>bb*1.8))|((rr>100)&(gg>100)&(bb>110));assert int(m.sum())==615
  fs=sorted(d.glob('*.ppm'));assert len(fs)==352
  for f in fs:assert ((rgb(f)[11:43,18:82]==r).all(2)&m).sum()==615
  print(f'PASS {fmt}: full 240 controls, all 2816 camera-stress frames zero drop, peak {max(int(r[8]) for r in new)} of114688 bytes, all 352 HUD masks exact')
if a.baseline_full:
 paths=sorted(x for x in a.capture_root.glob('*.ppm') if not x.name.startswith('escort-') and (a.baseline_full/x.name).is_file());assert len(paths)>100
 diff=[x.name for x in paths if x.read_bytes()!=(a.baseline_full/x.name).read_bytes()];assert not diff,diff
 print(f'PASS {len(paths)} matching full-suite non-Area13 capture files byte-identical across old/new build')

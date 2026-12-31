"""Actual native final olive-root arch material isolation and stress proof."""
from pathlib import Path
import argparse,hashlib,re,subprocess,tempfile,shutil
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','old_off','new_off'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v092/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,default=Path('release/v092/cap-prep/candidate/tests/psx_harness.c'))
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--source-frames',type=Path,default=Path('build/v091-stem-ref'))
p.add_argument('--old-makefile',type=Path,default=Path('release/v092/verify/Makefile'))
p.add_argument('--new-makefile',type=Path,default=Path('Makefile'))
p.add_argument('--generator',type=Path,default=Path('tools/make_escort_arch.py'))
p.add_argument('--packer',type=Path,default=Path('tools/pack_texture.py'))
p.add_argument('--packet-baseline',type=Path,default=Path('release/v092/cap-prep/candidate/build'))
p.add_argument('--baseline-full',type=Path)
p.add_argument('--skip-full',action='store_true')
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(new)-set(old)=={'escort_arch_texture.h'} and set(old)<=set(new) and {k for k in old if old[k]!=new[k]}=={'escort_scene.h'}
s=(a.source_baseline/'escort_scene.h').read_text();n=(a.source_current/'escort_scene.h').read_text()
o=s.replace('#include "escort_stone_texture.h"','#include "escort_stone_texture.h"\n#include "escort_arch_texture.h"')
o=o.replace(' RECT g={896,256,64,64};',' RECT arch={896,384,64,64};dialog_upload(&arch,(PackedTexture)PACKED_TEXTURE(escort_arch_rle));\n RECT g={896,256,64,64};',1)
i=o.index('static void escort_last_arch(');j=o.index('static void escort_last_world(',i)
before=o[i:j]
after=before.replace(' for(int j=0;j<6;j++)for(int i=0;i<8;i++){int k=(i+1)&7;texture_shade=160+i*5;escort_quad(r[j][i],r[j][k],r[j+1][i],r[j+1][k],3);}', ''' uint16_t old=tpage;tpage=escort_green_page;
 for(int j=0;j<6;j++)for(int i=0;i<8;i++){int k=(i+1)&7;
  Pos a=r[j][i],b=r[j][k],c=r[j+1][i],d=r[j+1][k];
  if(escort_far(a,b,c,2500)&&depth(d)>2500)continue;
  static const short shade[]={104,106,116,104,88,74,92,112};
  texture_shade=shade[i]+(j==1||j==2?10:0);
  f_texquad(a,b,c,d,(i%2)*32,128+(j%2)*32,(i%2)*32+31,159+(j%2)*32);}
 tpage=old;''')
assert o[:i]+after+o[j:]==n
print('PASS only the final arch material, upload and local UV/shade change; geometry, placement, gameplay, collision and far-depth rejection exact')
assert a.new_makefile.read_text()==a.old_makefile.read_text().replace('src/escort_stone_texture.h\n','src/escort_stone_texture.h src/escort_arch_texture.h\n')
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
print('PASS existing actual controller route reused exactly, new header dependency present')
with tempfile.TemporaryDirectory() as d:
 d=Path(d);(d/'src').mkdir();(d/'build').mkdir()
 shutil.copy(a.generator,d/'make_escort_arch.py');shutil.copy(a.packer,d/'pack_texture.py')
 subprocess.run(['python',str(d/'make_escort_arch.py')],cwd=d,check=True)
 assert (d/'src/escort_arch_texture.h').read_bytes()==(a.source_current/'escort_arch_texture.h').read_bytes()
words=[int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',(a.source_current/'escort_arch_texture.h').read_text())];decoded=[];i=0
while i<len(words):
 code=words[i];i+=1;k=code&0x7fff;assert k
 if code&0x8000:decoded.extend([words[i]]*k);i+=1
 else:decoded.extend(words[i:i+k]);i+=k
assert len(decoded)==4096 and all(0<x<0x8000 for x in decoded)
print('PASS independently reproducible 4,096 opaque RGB555 words; isolated 64×64 VRAM at (896,384)')
for base,original,off in [(a.source_baseline,s,a.old_off.parent/'src'),(a.source_current,n,a.new_off.parent/'src')]:
 b=files(base);m=files(off);assert set(b)==set(m) and {k for k in b if b[k]!=m[k]}=={'escort_scene.h'}
 f='static void escort_last_arch(void){'
 assert (off/'escort_scene.h').read_text()==original.replace(f,f+'\n return; /* diagnostic: suppress final arch only */',1)
print('PASS actual independent old/new arch-off source deltas')
def rgb(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
src=rgb(a.source_frames/'1455-010.png');areas=[(660,95,710,185),(719,40,805,88),(775,95,835,160),(808,170,865,225)]
z=np.concatenate([src[y0:y1,x0:x1].reshape(-1,3) for x0,y0,x1,y1 in areas]);q=[10,25,50,75,90];tar=np.percentile(z,q,axis=0).round().astype(int)
assert tar.tolist()==[[13,33,0],[36,57,6],[71,93,16],[87,113,22],[97,124,28]]
print('SOURCE later C1459.5 four local arch crops, olive bark and moss, aggregate quantiles:',tar.tolist(),'approximate local palette comparison, not exact perspective or whole-game accuracy')
def trace(d):return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith('ESCORTVIOLETCAP ')]
def bench(d):return next(l for l in (d/'trace.log').read_text().splitlines() if l.startswith('PASS ESCORTVIOLETCAP 600'))
selected={'final-flowers','approach','near','near-close','orbit-0','orbit-3'}
for fmt in ('exe','cue'):
 roots=(a.baseline,a.capture_root,a.old_off,a.new_off);dirs=[p/f'escortvioletcap-{fmt}' for p in roots];b,c,oo,no=dirs
 rows=[trace(d) for d in dirs]
 state=lambda rows:[s.rsplit(' polys ',1)[0] for s in rows]
 assert all(state(r)==state(rows[0]) for r in rows)
 assert bench(b)==bench(c) and 'updates 100' in bench(b) and 'overflow 0' in bench(b)
 total=changed=0;fs=sorted(b.glob('*.ppm'));assert len(fs)==17==len(rows[0]);scores=[]
 for f in fs:
  x,y,h,k=[rgb(d/f.name) for d in dirs];assert np.array_equal(h,k),f
  diff=(x!=y).any(2);u=(x!=h).any(2)|(y!=k).any(2);assert not (diff&~u).any(),f
  total+=int(diff.sum());changed+=int(diff.any())
  for d,im in zip(roots,(x,y,h,k)):assert np.array_equal(im,rgb(d/f'escortvioletcap-{"cue" if fmt=="exe" else "exe"}'/f.name)),(d,f)
  if f.stem.removeprefix('escortvioletcap-') in selected:
   qq=[np.percentile(im[(im!=off).any(2)],q,axis=0).round().astype(int) for im,off in ((x,h),(y,k))]
   score=[int(np.abs(t-tar).sum()) for t in qq];scores.append(score)
   print(f'PASS {fmt} {f.stem}: local RGB quantile distance {score[0]} -> {score[1]}')
 ss=np.array(scores)
 assert ss[:,1].sum()<ss[:,0].sum()
 print(f'PASS {fmt}: {len(fs)} matched controller views, {changed} changed; all {total:,} changes confined to actual arch support; off backgrounds and gameplay exact; aggregate selected local palette {ss[:,0].sum()} -> {ss[:,1].sum()}, {(ss[:,1]<ss[:,0]).sum()}/{len(ss)} improve')
 print(f'PASS {fmt}: {bench(c)}')
if not a.skip_full:
 for fmt in ('exe','cue'):
  log=(a.capture_root/f'test-{fmt}.log').read_text()
  assert sum(l.startswith('PASS') for l in log.splitlines())==240
  for phrase in ('PASS C witch 600 VBlanks, updates 300 max polygons 1287 overflow 0','PASS C pond 600 VBlanks, updates 300 max polygons 934 overflow 0','PASS C daylight 600 VBlanks updates 150 max polygons 1437 overflow 0','PASS C luminous angular green form approached without invented effect','PASS C last local lower passage reached at unchanged 4/5','PASS C local final boundary retains control and HP, no quest-success trigger'):
   assert phrase in log,phrase
  d=a.capture_root/f'escortpacket-{fmt}';b=a.packet_baseline/f'escortpacket-{fmt}'
  lines=lambda p,tag:[l.split() for l in (p/'trace.log').read_text().splitlines() if l.startswith(tag)]
  old=lines(b,'PACKET ');new=lines(d,'PACKET ');assert len(old)==len(new)==2816 and old==new
  assert all(int(r[-1])==0 for r in new) and lines(d,'PACKETTOTAL ')==[['PACKETTOTAL','overflow','0','cap','114688']]
  r=rgb(b/'escortpacket-interior-center-008.ppm')[11:43,18:82];rr,gg,bb=r.transpose(2,0,1);m=((rr>100)&(rr>gg*1.6)&(rr>bb*1.8))|((rr>100)&(gg>100)&(bb>110));assert int(m.sum())==615
  fs=sorted(d.glob('*.ppm'));assert len(fs)==352
  for f in fs:assert ((rgb(f)[11:43,18:82]==r).all(2)&m).sum()==615
  print(f'PASS {fmt}: full 240 controls, all 2816 camera-stress frames zero drop, packet counts identical, peak {max(int(r[8]) for r in new)} of114688 bytes, all 352 HUD masks exact')
  d=a.capture_root/f'escortfirstpacket-{fmt}';b=a.packet_baseline/f'escortfirstpacket-{fmt}'
  old=lines(b,'PACKET ');new=lines(d,'PACKET ');assert len(old)==len(new)==256 and old==new and all(int(r[-1])==0 for r in new)
  fs=sorted(d.glob('*.ppm'));assert len(fs)==32
  for f in fs:assert ((rgb(f)[11:43,18:82]==r).all(2)&m).sum()==615
  print(f'PASS {fmt}: additional 256 first-bloom stress updates zero drop, 32 HUD masks exact')
if a.baseline_full:
 paths=sorted(x for x in a.capture_root.glob('*.ppm') if not x.name.startswith('escort-') and (a.baseline_full/x.name).is_file());assert len(paths)>100
 diff=[x.name for x in paths if x.read_bytes()!=(a.baseline_full/x.name).read_bytes()];assert not diff,diff
 print(f'PASS {len(paths)} matching full-suite non-Area13 capture files byte-identical across old/new build')

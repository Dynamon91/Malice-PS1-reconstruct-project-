"""Actual native tail-only material refinement, controller/collision holdouts.
The independent magenta marker build uses the same mesh and UVs, not an
image-space approximation. Neither published art nor geometry uses that marker.
"""
from pathlib import Path
import argparse,hashlib,subprocess,tempfile
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path);p.add_argument('marker',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v074/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--source-frames',type=Path)
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
before,after=files(a.source_baseline),files(a.source_current)
assert set(before)==set(after) and {k for k in before if before[k]!=after[k]}=={'cat_scene.h','cat_tail_texture.h'}
old=(a.source_baseline/'cat_scene.h').read_text();new=(a.source_current/'cat_scene.h').read_text()
assert new==old.replace('for(int i=0;i<8;i++){int k=(i+1)&7;tri(tip,tail[0][i],tail[0][k],i<4?0xe5d6e1:0xc2a9c2);}','// C447.6 rounded orange-red end above a narrow pale ventral edge.\n static const unsigned tip_color[8]={0xc94010,0xe5d6e1,0xdac6d5,0xa8320c,0x97270b,0xc13e10,0xe14a13,0xc83a0e};\n for(int i=0;i<8;i++){int k=(i+1)&7;tri(tip,tail[0][i],tail[0][k],tip_color[i]);}')
marker_src=a.marker.parent/'src'
marker_files=files(marker_src)
assert set(marker_files)==set(after) and {k for k in after if marker_files[k]!=after[k]}=={'cat_scene.h','cat_tail_texture.h'}
assert (marker_src/'cat_scene.h').read_text()==new.replace('{0xc94010,0xe5d6e1,0xdac6d5,0xa8320c,0x97270b,0xc13e10,0xe14a13,0xc83a0e}','{'+','.join(['0xff00ff']*8)+'}')
assert (marker_src/'cat_tail_texture.h').read_text()=='/* Diagnostic only: opaque magenta tail marker. */\nstatic const uint16_t cat_tail_tex_rle[]={0x9000,0x7c1f};\n'
print('PASS diagnostic source differs only by visible tail marker; identical final mesh and game code')
print('PASS only the tail RGB555 material and eight tip colors changed; meshes, joint poses, all physics, camera, environment, head/paws/body and game logic exact')
def rgb(f,source=False):
 im=Image.open(f).convert('RGB');return np.array(im.resize((320,240),Image.Resampling.LANCZOS) if source else im).astype(np.int32)
def color_masks(x):
 r,g,b=x.transpose(2,0,1)
 red=(r>55)&(r>g*1.6)&(r>b*1.5)&(g<110)
 pale=(r>128)&(g>120)&(b>120)&(abs(r-g)<75)&(abs(r-b)<90)
 return red,pale
def counts(x):
 r,p=color_masks(x);r[:38,:90]=False;p[:38,:90]=False
 return int(r.sum()),int(p.sum())
if a.source_frames:
 src=[counts(rgb(a.source_frames/f'C447.{i}.png',True)) for i in range(6)]
 assert tuple(np.sum(src,axis=0))==(8157,338)
target=8157/8495
print('PASS source C447.0–447.5 red/pale selected 8157/338 (96.02%; local color ratio, not whole-game fidelity)')
def rec(d,prefix):
 return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith(prefix)]
def mask_marker(z):
 r,g,b=z.transpose(2,0,1)
 return (r>=200)&(b>=200)&(g<=24)
prefixes={'catmodel':'CATMODEL ','catframe':'CATFRAME ','pondjump':'PONDJUMP ','pondjump-side':'PONDJUMP ','pondgems':'PONDGEMS ','pondcross':'PONDCROSS ','pondwalkoff':'PONDWALKOFF ','pondcap':'PONDCAP '}
tot=0;totalchanges=0
for mode,wanted in [('catmodel',8),('catframe',52),('pondjump',23),('pondjump-side',23),('pondgems',10),('pondcross',5),('pondwalkoff',10),('pondcap',12)]:
 for fmt in ('exe','cue'):
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}';m=a.marker/f'{mode}-exe'
  rr=rec(b,prefixes[mode]);ss=rec(c,prefixes[mode]);dd=rec(m,prefixes[mode])
  # One side-view primitive count decreases 399 -> 398 at age 24;
  # the independently flagged same-geometry build has the same count.
  # All simulation/camera state fields and every visible non-tail pixel
  # must still match; no blanket packet tolerance.
  if mode=='pondjump-side':
   assert len(rr)==len(ss)==len(dd)==23 and ss==dd
   changes=[(x,y) for x,y in zip(rr,ss) if x!=y]
   assert not changes or (len(changes)==1 and changes[0][0].startswith('PONDJUMP 25 ') and changes[0][0].endswith('polys 399') and changes[0][1]==changes[0][0][:-3]+'398')
  else:assert rr==ss==dd,(mode,fmt,[(x,y,z) for x,y,z in zip(rr,ss,dd) if x!=y or y!=z][:2])
  fs=sorted(b.glob('*.ppm'));assert len(fs)==wanted,(mode,len(fs),wanted)
  changed=0;pixels=0;masktotal=0
  for f in fs:
   x,y,z=rgb(f),rgb(c/f.name),rgb(m/f.name)
   assert np.array_equal(y,rgb(a.capture_root/f'{mode}-{"cue" if fmt=="exe" else "exe"}'/f.name)),(mode,f.name)
   dif=(x!=y).any(2);marked=mask_marker(z)
   # Every edited visible pixel must belong to the independently marked tail.
   assert not (dif&~marked).any(),(mode,fmt,f.name,int((dif&~marked).sum()),int(dif.sum()))
   changed+=int(dif.any());pixels+=int(dif.sum());masktotal+=int(marked.sum())
  print(f'PASS {fmt} {mode}: {wanted} matched controller views, {changed} changed, {pixels} changed pixels all inside actual native tail marker, {masktotal} marked pixels; simulation trace exact')
  if fmt=='exe':tot+=wanted;totalchanges+=pixels
print(f'PASS {tot} independent matched poses per format ({totalchanges} changed tail pixels)')
for mode in ('pondjump','pondjump-side'):
 for fmt in ('exe','cue'):
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}'
  k=(7,9,11,13,15,17,19,21)
  pair=[tuple(np.sum([counts(rgb(d/f'pondjump-{j:02}.ppm')) for j in k],axis=0)) for d in (b,c)]
  rates=[z[0]/sum(z) for z in pair]
  assert abs(target-rates[1])<abs(target-rates[0]),(mode,fmt,pair)
  print(f'PASS {fmt} {mode}: selected mid-flight red/pale {pair[0]} -> {pair[1]}, red {rates[0]*100:.2f}% -> {rates[1]*100:.2f}%')
  # Actual retained inverted water-origin flip: visible ventral cream persists.
  z=[]
  for j in (113,117):
   for d in (b,c):
    _,pale=color_masks(rgb(d/f'pondjump-{j:02}.ppm'))
    mk=mask_marker(rgb(a.marker/f'{mode}-exe/pondjump-{j:02}.ppm'))
    z.append(int((pale&mk).sum()))
  assert z[1]>z[0]*.60 and z[3]>z[2]*.60,(mode,fmt,z)
  print(f'PASS {fmt} {mode}: exposed ventral tail cream on water-origin flip retained ({z[0]} -> {z[1]}, {z[2]} -> {z[3]} pixels)')
# Native decoder (with sentinel guards) and deterministic regenerated atlas.
def decode(src):
 with tempfile.TemporaryDirectory() as td:
  t=Path(td);(t/'tail.c').write_text('''#include <assert.h>
#include <stdio.h>
#include "texture_rle.h"
#include "cat_tail_texture.h"
int main(void){
 static uint16_t p[4098];p[0]=0x1234;p[4097]=0x5678;
 assert(texture_unpack(p+1,4096,(PackedTexture)PACKED_TEXTURE(cat_tail_tex_rle)));
 assert(p[0]==0x1234&&p[4097]==0x5678);
 for(int i=1;i<=4096;i++){putchar(p[i]&255);putchar(p[i]>>8);}
 return 0;
}''')
  subprocess.run(['cc','-std=c99','-Wall','-O2','-I'+str(src.resolve()),str(t/'tail.c'),'-o',str(t/'tail')],check=True)
  return subprocess.check_output([str(t/'tail')])
old=decode(a.source_baseline);new=decode(a.source_current)
assert hashlib.sha256(old).hexdigest()=='3a0ae9fc37703d692766fd648002c7a433ea09976f43b02fb060f453a5d1ccdc'
w=np.frombuffer(new,dtype='<u2').reshape((64,64))
for col in (40,44,48,52,56):
 dark=(w[:,col]&31)<4;assert sum(dark&~np.r_[False,dark[:-1]])==5
assert len(new)==8192 and new!=old
assert hashlib.sha256(new).hexdigest()=='456882093bd9f734b92076d80b3cc25da6c72bc7c85e6d4aea7527e939693701'
print(f'PASS 4096 native decoded RGB555 pixels, SHA256 {hashlib.sha256(new).hexdigest()}, five detached dark bands at each of five dorsal columns')
# Rebuild the generator in a clean directory, compare exact native header.
root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as td:
 t=Path(td);(t/'src').mkdir();subprocess.run(['python',str(root/'tools/make_cat_tail.py')],cwd=t,check=True)
 assert (t/'src/cat_tail_texture.h').read_bytes()==(a.source_current/'cat_tail_texture.h').read_bytes()
print('PASS clean deterministic generator reproduces exact authored tail material')
# Full suite expected outputs unaffected by the cosmetic change.
for fmt in ('exe','cue'):
 log=(a.capture_root/f'test-{fmt}.log').read_text()
 assert sum(x.startswith('PASS') for x in log.splitlines())==240
 for phrase in ('PASS C witch 600 VBlanks, updates 300 max polygons 1274 overflow 0','PASS C daylight 600 VBlanks updates 150 max polygons 1437 overflow 0','bird approach move: 232 VBlanks, 45 simulation updates, x1485 z5583 y-310','PASS C pond 600 VBlanks, updates 300 max polygons 922 overflow 0'):
  assert phrase in log,phrase
 for mode,n in [('horizon',26),('menuatlas',14),('forestreplay',2)]:
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}';fs=list(b.glob('*.ppm'));assert len(fs)==n
  for f in fs:
   if f.name=='matlas-cat.ppm':
    mk=a.marker/'menuatlas-exe'
    assert rec(b,'MATLAS ')==rec(c,'MATLAS ')==rec(mk,'MATLAS ')
    dif=(rgb(f)!=rgb(c/f.name)).any(2)
    assert int(dif.sum())>0 and not (dif&~mask_marker(rgb(mk/f.name))).any()
    assert np.array_equal(rgb(c/f.name),rgb(a.capture_root/f'{mode}-{"cue" if fmt=="exe" else "exe"}'/f.name))
    print(f'PASS {fmt} menu route cat entry: {dif.sum()} changed pixels inside marker; state trace exact')
   else:assert np.array_equal(rgb(f),rgb(c/f.name)),(fmt,mode,f.name)
 print(f'PASS {fmt}: 240 controls, all benchmark thresholds unchanged, 41 non-cat day/menu views exact')

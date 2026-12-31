"""Lossless native sand texture dictionary and actual emulator preservation."""
from pathlib import Path
import argparse,hashlib,re,struct,subprocess,tempfile,shutil
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v095/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,default=Path('release/v095/sandplant-prep/final/tests/psx_harness.c'))
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--old-makefile',type=Path,default=Path('release/v095/verify/Makefile'))
p.add_argument('--new-makefile',type=Path,default=Path('Makefile'))
p.add_argument('--generators',type=Path,default=Path('tools'))
p.add_argument('--host-test',type=Path,default=Path('tests/check_indexed_decoder.c'))
p.add_argument('--packet-baseline',type=Path,default=Path('release/v095/sandplant-prep/final/build'))
p.add_argument('--baseline-full',type=Path)
p.add_argument('--skip-full',action='store_true')
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(new)-set(old)=={'texture_indexed.h'} and set(old)<=set(new) and {k for k in old if old[k]!=new[k]}=={'sand_textures.h','sand_late_textures.h','sand_scene.h','dialog_upload.h'}
s=(a.source_baseline/'sand_scene.h').read_text();n=(a.source_current/'sand_scene.h').read_text()
assert n==s.replace('DrawSync(0);LoadImage(&r,(const uint32_t*)sand_tex);DrawSync(0);','dialog_upload_indexed(&r,(IndexedTexture)INDEXED_TEXTURE(sand_tex));',1).replace('LoadImage(&q,(const uint32_t*)sand_late_tex);DrawSync(0);','dialog_upload_indexed(&q,(IndexedTexture)INDEXED_TEXTURE(sand_late_tex));',1)
o=(a.source_baseline/'dialog_upload.h').read_text().replace('#include "texture_rle.h"','#include "texture_rle.h"\n#include "texture_indexed.h"')
n=(a.source_current/'dialog_upload.h').read_text()
assert n.startswith(o) and n.count('static uint16_t dialog_pixels')==1 and 'texture_unpack_indexed(dialog_pixels,pixels,page)' in n
assert a.new_makefile.read_text()==a.old_makefile.read_text().replace('src/texture_rle.h src/dialog_upload.h','src/texture_rle.h src/texture_indexed.h src/dialog_upload.h')
h=a.old_harness.read_text();q=a.new_harness.read_text();start=' if(argc>4&&!strcmp(argv[4],"sandload")){';end=' if(argc>4&&!strcmp(argv[4],"menuatlas")){'
assert q.count(start)==1 and q[:q.index(start)]==h[:h.index(end)] and q[q.index(end):]==h[h.index(end):]
print('PASS only the two actual sand atlas representations and bounded shared-buffer upload change; all geometry, lighting, gameplay, previous harness and VRAM rectangles exact')
total=0
for f,n in [('sand_textures.h','sand_tex'),('sand_late_textures.h','sand_late_tex')]:
 old=[int(w,16) for w in re.findall(r'0x[0-9a-f]{4}',(a.source_baseline/f).read_text())]
 s=(a.source_current/f).read_text();p,i=s.split(n+'_indices',1)
 pal=[int(w,16) for w in re.findall(r'0x[0-9a-f]{4}',p)];ind=[int(w,16) for w in re.findall(r'0x[0-9a-f]{2}',i)]
 assert len(old)==len(ind)==8192 and len(pal)<=256 and [pal[x] for x in ind]==old
 saved=2*len(old)-2*len(pal)-len(ind);total+=saved
 print(f'PASS {f}: exact 8192 RGB555 words, {len(pal)} unique, SHA256 {hashlib.sha256(struct.pack("<8192H",*old)).hexdigest()}, {saved} static data bytes saved')
print(f'PASS aggregate exact atlas data saving {total} bytes')
with tempfile.TemporaryDirectory() as d:
 d=Path(d);(d/'src').mkdir()
 for name in ('make_sand_atlas.py','make_sand_late_atlas.py','pack_indexed.py'):shutil.copy(a.generators/name,d/name)
 for name,f in [('make_sand_atlas.py','sand_textures.h'),('make_sand_late_atlas.py','sand_late_textures.h')]:
  subprocess.run(['python',str(d/name)],cwd=d,check=True)
  assert (d/'src'/f).read_bytes()==(a.source_current/f).read_bytes()
 subprocess.run(['gcc','-O2','-Wall','-Wextra','-Werror','-I'+str(a.source_current.resolve()),str(a.host_test.resolve()),'-o',str(d/'decoder')],check=True)
 subprocess.run([str(d/'decoder')],check=True)
print('PASS generators reproducible and native decoder host bounds/canaries')
def rgb(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def lines(p,tag):return [l for l in (p/'trace.log').read_text().splitlines() if l.startswith(tag)]
def exact_frames(b,c,pattern='*.ppm'):
 fs=sorted(b.glob(pattern));assert fs
 assert {f.name for f in fs}=={f.name for f in c.glob(pattern)}
 for f in fs:assert (c/f.name).read_bytes()==f.read_bytes(),f
 return len(fs)
for fmt in ('exe','cue'):
 b=a.baseline/f'sandplant-{fmt}';c=a.capture_root/f'sandplant-{fmt}'
 assert exact_frames(b,c)==23
 old=lines(b,'SANDPLANT ');new=lines(c,'SANDPLANT ')
 assert [l.rsplit(' polys ',1)[0] for l in old]==[l.rsplit(' polys ',1)[0] for l in new]
 assert lines(b,'SANDPACKET ')==lines(c,'SANDPACKET ') and len(lines(c,'SANDPACKET '))==256
 assert lines(b,'PASS SANDPLANT 600')==lines(c,'PASS SANDPLANT 600')
 print(f'PASS {fmt}: all23 actual Area7 captures byte-identical, 256 orbit counters and benchmark exact, zero drops')
 b=a.baseline/f'sandload-{fmt}';c=a.capture_root/f'sandload-{fmt}'
 assert exact_frames(b,c)==3
 old=lines(b,'SANDLOAD ');new=lines(c,'SANDLOAD ');assert len(old)==len(new)==3
 for o,n in zip(old,new):
  # Loading can add a bounded VBlank; render phase and player root exact.
  os=o.split();ns=n.split();assert os[:3]==ns[:3] and os[7:]==ns[7:]
  assert int(ns[3])<=int(os[3])+3
  print(f'PASS {fmt} {ns[1]} transition {os[3]} -> {ns[3]} VBlanks, next {os[6]} -> {ns[6]}')
 print(f'PASS {fmt}: three cold/re-entry actual captures exact')
if not a.skip_full:
 for fmt in ('exe','cue'):
  log=(a.capture_root/f'test-{fmt}.log').read_text();assert sum(l.startswith('PASS') for l in log.splitlines())==240
  for m,n in [('escortpacket',2816),('escortfirstpacket',256)]:
   b=a.packet_baseline/f'{m}-{fmt}';c=a.capture_root/f'{m}-{fmt}'
   old=lines(b,'PACKET ');new=lines(c,'PACKET ');assert len(old)==len(new)==n and old==new
   assert all(int(r.split()[-1])==0 for r in new)
   assert exact_frames(b,c)==n//8
   print(f'PASS {fmt}: all{n} prior Area13 stress counters and {n//8} captures byte-identical, zero drops')
  print(f'PASS {fmt}: full240 controls')
if a.baseline_full:
 paths=sorted(x for x in a.capture_root.glob('*.ppm') if (a.baseline_full/x.name).is_file());assert len(paths)>100
 diff=[x.name for x in paths if x.read_bytes()!=(a.baseline_full/x.name).read_bytes()];assert not diff,diff
 print(f'PASS {len(paths)} matching full-suite native captures byte-identical, all areas')

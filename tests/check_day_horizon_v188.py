"""Verify local panorama RGB555 content, packet timing and native frames."""
from pathlib import Path
import re,sys
import numpy as np
from PIL import Image
old,new,diag=map(Path,sys.argv[1:4])
for f in (old/'src').iterdir():
 if f.name not in ('day_horizon_texture.h','calibration.c','forest_scene.h','cat_scene.h','day_scene.h','menu_scene.h'):
  assert f.read_bytes()==(new/'src'/f.name).read_bytes()
# Verify exact scope of the discovered VRAM restoration fix.
for name,removed,original in [
 ('calibration.c','static uint16_t tpage,facepage;\n/* Upper VRAM face tiles are reused by the cat and day scenes. */\nstatic unsigned forest_face_dirty;','static uint16_t tpage,facepage;'),
 ('cat_scene.h',' forest_face_dirty|=2;cat_load_model();forest_reload_shared();',' cat_load_model();forest_reload_shared();'),
 ('day_scene.h',' forest_face_dirty|=3;RECT r=',' RECT r='),
 ('menu_scene.h','menu_atlas_load(0);forest_reload_shared();forest_restore_face();forest_mode=1;','menu_atlas_load(0);forest_reload_shared();forest_mode=1;')]:
 a=(new/'src'/name).read_text();assert a.count(removed)==1 and a.replace(removed,original)==(old/'src'/name).read_text(),name
a=(new/'src/forest_scene.h').read_text();i=a.index('/* Restore only overwritten normal Alice face tiles');j=a.index('static void forest_mesh_init(void)',i)
assert a[:i]+a[j:]==(old/'src/forest_scene.h').read_text()
assert 'forest_face_dirty&1' in a[i:j] and 'forest_face_dirty&2' in a[i:j] and 'forest_face_dirty=0' in a[i:j]
print('PASS source modifications limited to horizon texture and explicit dirty normal-face VRAM restoration')
def decode(root):
 s=(root/'src/day_horizon_texture.h').read_text()
 def words(name):
  t=s.split(name+'[')[1].split('};')[0]
  return [int(v,16) for v in re.findall(r'0x[0-9a-f]{4}',t)]
 def unpack(name):
  a=words(name);out=[];packets=[];i=0
  while i<len(a):
   n=a[i];packets.append(n);i+=1
   if n&0x8000:out.extend([a[i]]*(n&32767));i+=1
   else:out.extend(a[i:i+n]);i+=n
  assert len(out)==8192
  return np.asarray(out,dtype=np.uint16).reshape(64,128),packets,len(a)
 a,ap,al=unpack('day_horizon_page0_rle');b,bp,bl=unpack('day_horizon_page1_rle')
 p=np.concatenate((a,b),1);idx=np.empty((64,512),dtype=np.uint8);idx[:,0::2]=p&255;idx[:,1::2]=p>>8
 pal=np.asarray(words('day_horizon_clut'),dtype=np.uint16)
 return pal[idx],(ap,bp),(al,bl),pal
a,ap,al,ac=decode(old);b,bp,bl,bc=decode(new)
assert ap==bp and al==bl==(5913,6109)
mask=np.asarray(Image.open(new/'build/day-horizon-local-mask.png'))>0
assert mask.shape==a.shape and np.count_nonzero(~mask)==25340
changed=np.count_nonzero(a!=b);assert not np.any((a!=b)&~mask) and changed==6271
print('PASS exact original two RLE packet sequences and compressed lengths:',al)
print('PASS independent foreground rock refinement:',changed,'changed RGB555 words; 25340 non-local words exactly preserved,',len(set(bc.tolist())),'unique palette words')
def records(f):return [l for l in f.read_text().splitlines() if l.startswith(('PASS','bird ','HORIZON'))]
for fmt in ('exe','cue'):
 for mode,num in [('horizon',108),('full',320)]:
  a=old/'build'/f'{mode}-{fmt}';b=new/'build'/f'{mode}-{fmt}'
  assert records(a/'trace.log')==records(b/'trace.log')
  names=sorted((a/'build').glob('*.ppm'));assert len(names)==num
  changed=0;pixels=0;face_changed=0
  face_names={'day-return-a.ppm','moon-return-a.ppm','fire-return-a.ppm','escort-return-a.ppm','sand-return-a.ppm'}
  cat_reference=np.asarray(Image.open(a/'build/cat-return-a.ppm'))
  for p in names:
   x,y=np.asarray(Image.open(p)),np.asarray(Image.open(b/'build'/p.name))
   m=np.any(x!=y,2)
   if m.any():
    if p.name in face_names:
     assert mode=='full' and int(m.sum())==133 and not m[:127,:].any() and not m[151:,:].any() and not m[:,:160].any() and not m[:,170:].any(),p.name
     if p.name!='sand-return-a.ppm':
      assert np.array_equal(y[m],cat_reference[m]),p.name
     face_changed+=1
    else:
     assert p.name.startswith('day-') and not m[120:,:].any(),p.name
     changed+=1;pixels+=int(m.sum())
  print(fmt,mode,'PASS',num,'matched views,',changed,'horizon-only changes',pixels,'pixels; all horizon differences y<120; control records exact')
  if mode=='full':
   assert face_changed==5
   print(fmt,'PASS five previously corrupted normal-face return captures corrected, 133 face-only pixels each; four equal known intact open face, fifth is intended blink')
  if mode=='horizon':
   assert any('128 orbit increments, 1 full wraps, 2 page crossings, 54 split-page views' in s for s in records(b/'trace.log'))
  else:
   assert sum(s.startswith('PASS') for s in records(b/'trace.log'))==240
   assert sum(s.startswith('bird ') for s in records(b/'trace.log'))==6
for mode in ('horizon','full'):
 a=new/'build'/f'{mode}-exe'/'build';b=new/'build'/f'{mode}-cue'/'build'
 for p in a.glob('*.ppm'):assert p.read_bytes()==(b/p.name).read_bytes(),p.name
print('PASS all EXE and CUE native images exact')

for fmt in ('exe','cue'):
 lines=(diag/'build'/f'faceprobe-{fmt}'/'trace.log').read_text().splitlines()
 assert 'FACE cat-return count 1' in lines and 'FACE day-return count 2' in lines
 assert 'FACE record 0 dirty 2 open-before 0 blink-before 4096 open-after 0 blink-after 0' in lines
 day=[l for l in lines if l.startswith('FACE record 1 dirty 3 ')]
 assert len(day)==1
 m=re.fullmatch(r'FACE record 1 dirty 3 open-before (\d+) blink-before (\d+) open-after 0 blink-after 0',day[0])
 assert m and int(m[1])>0 and int(m[2])>0
 print(fmt,'PASS actual GPU StoreImage readback: cat blink 4096 corrupt words -> 0; day open/blink',m[1],m[2],'corrupt words -> 0 each (separate diagnostic build)')

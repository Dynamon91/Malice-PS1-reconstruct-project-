"""Native 6/1/1 airborne red light on existing appendages; shape preserved."""
from pathlib import Path
import argparse,hashlib,re,tempfile,shutil,subprocess
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','route_baseline','old_off'):p.add_argument(v,type=Path)
p.add_argument('--new-neutral-exe',type=Path,required=True)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,required=True)
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,required=True)
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
b,n=files(a.source_baseline),files(a.source_current)
assert set(n)==set(b) and {k for k in b if b[k]!=n[k]}=={'wing_scene.h'}
s=(a.source_baseline/'wing_scene.h').read_text();t=(a.source_current/'wing_scene.h').read_text()
i=t.index('static void wing_appendage_draw(');j=t.index('/* Narrower lower',i)
x=s.index('static void wing_appendage_draw(');y=s.index('/* Narrower lower',x)
assert s[:x]==t[:i] and s[y:]==t[j:]
# Only temporary tint math and its four use sites, all existing mesh
# point coordinates, blend, topology and UVs remain byte-exact.
body=t[i:j].replace('int rise=0;\n if(!wing_tutorial&&!grounded){\n  rise=','if(!wing_tutorial&&!grounded){\n  int rise=')
a0=body.index(' // C240/242.25 show saturated red');b0=body.index(' for(int j=0;j<3;j++){',a0)
body=body[:a0]+body[b0:]
body=body.replace('texture_tint=front;','texture_tint=0xa2a28b;').replace('texture_tint=rear;','texture_tint=0x8b7864;').replace(',edge0);',',0x742318);').replace(',edge1);',',0xb64014);')
assert body==s[x:y]
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
assert (a.old_off/'malice-calibration.exe').read_bytes()==a.new_neutral_exe.read_bytes()
print('PASS only late airborne appendage tint changes; exact prior shape, UV, atlas, topology, physics and controls; appendage-off diagnostic EXE identical')
def img(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def lines(d,tag):return [x for x in (d/'trace.log').read_text().splitlines() if x.startswith(tag)]
def states(l):return [x.split(' packetbytes ')[0] for x in l]
def exact_frames(b,c,pattern='*.ppm'):
 fs=sorted(b.glob(pattern));assert fs
 assert {f.name for f in fs}=={f.name for f in c.glob(pattern)}
 for f in fs:assert (c/f.name).read_bytes()==f.read_bytes(),f
 return len(fs)
for fmt in ('exe','cue'):
 assert sum(l.startswith('PASS') for l in (a.capture_root/f'test-{fmt}.log').read_text().splitlines())==240
 b=a.route_baseline/f'wingmodel-{fmt}';c=a.capture_root/f'wingmodel-{fmt}'
 assert states(lines(b,'WINGMODEL '))==states(lines(c,'WINGMODEL '))
 assert lines(b,'WINGBENCH ')==lines(c,'WINGBENCH ') and lines(b,'WINGSTRESS ')==lines(c,'WINGSTRESS ')
 assert exact_frames(b,c)==67
 print(f'PASS {fmt}: all 67 earlier views, records and pacing exact')
 r0=a.route_baseline/f'winglate-{fmt}';r1=a.capture_root/f'winglate-{fmt}'
 o=a.old_off/f'winglate-{fmt}'
 logs=[states(lines(x,'WINGLATE ')) for x in (r0,r1,o)]
 assert all(x==logs[0] for x in logs) and len(logs[0])==68
 assert all(x.endswith('drop 0') for x in lines(r1,'WINGLATE '))
 assert lines(r0,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 1110 peak 42920 overflow 0']
 assert lines(r1,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 1110 peak 42920 overflow 0']
 names=[{f.name for f in d.glob('winglate-*.ppm')} for d in (r0,r1,o)]
 assert all(x==names[0] for x in names) and len(names[0])==68
 pixels=changed=0
 changed_names=[]
 for f in sorted(names[0]):
  x,y,u=[img(d/f) for d in (r0,r1,o)]
  m=np.any(x!=y,axis=2);so=np.any(x!=u,axis=2);sn=np.any(y!=u,axis=2)
  assert np.array_equal(so,sn),f
  assert not np.any(m&~so),f
  pixels+=int(m.sum());changed+=int(m.any())
  if m.any():changed_names.append(f)
 assert (pixels,changed)==(7661,7)
 assert changed_names==['winglate-advance-0072.ppm','winglate-advance-0076.ppm','winglate-advance-0080.ppm','winglate-advance-0084.ppm','winglate-advance-0088.ppm','winglate-advance-0092.ppm','winglate-stump.ppm']
 print(f'PASS {fmt}: seven altered late airborne views, 7661 changes solely appendage pixels; every visible appendage mask identical, actual gameplay states exact')
 print(f'PASS {fmt}: 329 actual moving updates, exactly1110 VBlanks, peak42920 unchanged, zero rejects; terminal Continue intact')
 for mode,tag,num in [('escortpacket','PACKET ',2816),('escortfirstpacket','PACKET ',256),('sandplant','SANDPACKET ',256),('sandrock','SANDROCKPACKET ',256),('sandlight','SANDLIGHTPACKET ',256),('firecorridor','FIREPACKET ',512),('fireleaf','FIRELEAFPACKET ',256),('fireoverhead','FIREOVERHEADPACKET ',256),('mooncorridor','MOONPACKET ',768)]:
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}'
  assert lines(b,tag)==lines(c,tag) and len(lines(c,tag))==num
  assert exact_frames(b,c)>0
  print(f'PASS {fmt}: {mode} {num} earlier stress records and captures exact')
 for m in ['humanexact','humanwalk','moonload','sandrocklate','fireboundary','witchactor','witch-idle','riddlepose']:
  assert exact_frames(a.baseline/f'{m}-{fmt}',a.capture_root/f'{m}-{fmt}')>0
 print(f'PASS {fmt}: current human, witch, riddle scene and other side route images unchanged')
# Selected source red-pixel quantiles, C240 and C242.25. Different
# viewpoints and phases; no overall fidelity claim.
ref=[np.array([[88,0,0],[138,2,0],[191,11,5]]),np.array([[183,0,0],[228,2,0],[239,12,5]])]
off=img(a.old_off/'winglate-exe/winglate-advance-0080.ppm')
scores=[]
for root in (a.route_baseline,a.capture_root):
 im=img(root/'winglate-exe/winglate-advance-0080.ppm')
 v=im[np.any(im!=off,axis=2)]
 v=v[(v[:,0]>v[:,1]*1.6)&(v[:,0]>v[:,2]*1.8)&(v[:,0]>45)]
 assert len(v)==1463
 quant=np.percentile(v,[25,50,75],axis=0)
 scores.append([int(np.abs(quant-r).sum()) for r in ref])
assert scores==[[147,375],[126,128]],scores
print('PASS selected red RGB distances C240 147->126, C242.25 375->128, same native visible mask')
paths=sorted(x for x in a.capture_root.glob('*.ppm') if (a.baseline/x.name).is_file());assert len(paths)>=320
diff=[x.name for x in paths if x.read_bytes()!=(a.baseline/x.name).read_bytes()]
assert set(diff)=={'wing-late-stump.ppm'},diff
print(f'PASS {len(paths)-len(diff)} matching unrelated full-suite frames identical; {len(diff)} intentional airborne red-light visible changes')

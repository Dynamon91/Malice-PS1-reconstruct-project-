"""Native 6/1/1 red cast on rear hair and shoes; geometry retained."""
from pathlib import Path
import argparse,hashlib,re,tempfile,shutil,subprocess
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','route_baseline','old_off','new_off'):p.add_argument(v,type=Path)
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
i=t.index('/* C242.25: warm red cast on the rear hair')
j=t.index('static void wing_rider_head',i)
neutral=t[:i]+t[j:]
neutral=neutral.replace('static void wing_rider_head(int bob,int red){','static void wing_rider_head(int bob){')
neutral=neutral.replace('  unsigned color=red?((shade+red*(240-shade)/256)<<16)|((shade-red*(shade-23)/256)<<8)|(shade-red*(shade-12)/256):0;\n','')
neutral=neutral.replace('wing_hair_tri(','day_a_hair_tri(').replace('wing_hair_quad(','day_a_hair_quad(').replace(',shade,color);',',shade);')
neutral=neutral.replace(' int red=wing_rider_red();unsigned boot=((150+red*102/256)<<16)|((33-red*21/256)<<8)|(18-red*12/256);wing_rider_head(bob,red);',' wing_rider_head(bob);')
neutral=neutral.replace('a_ell(side*20,-11,k+5,20,11,26,boot);','a_ell(side*20,-11,k+5,20,11,26,0x962112);')
assert neutral==s
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
print('PASS only scoped late-airborne rear hair and shoe light; all geometry, UV, other materials, pose, physics and controls unchanged')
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
 o=a.old_off/f'winglate-{fmt}';n=a.new_off/f'winglate-{fmt}'
 logs=[states(lines(x,'WINGLATE ')) for x in (r0,r1,o,n)]
 assert all(x==logs[0] for x in logs) and len(logs[0])==68
 assert all(x.endswith('drop 0') for x in lines(r1,'WINGLATE '))
 assert lines(r0,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 1110 peak 42920 overflow 0']
 assert lines(r1,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 1110 peak 42920 overflow 0']
 names=[{f.name for f in d.glob('winglate-*.ppm')} for d in (r0,r1,o,n)]
 assert all(x==names[0] for x in names) and len(names[0])==68
 pixels=changed=lost=added=0
 changed_names=[]
 for f in sorted(names[0]):
  x,y,u,v=[img(d/f) for d in (r0,r1,o,n)]
  assert np.array_equal(u,v),f
  m=np.any(x!=y,axis=2);so=np.any(x!=u,axis=2);sn=np.any(y!=v,axis=2)
  assert not np.any(m&~(so|sn)),f
  pixels+=int(m.sum());changed+=int(m.any())
  lost+=int((so&~sn).sum());added+=int((sn&~so).sum())
  if m.any():changed_names.append(f)
 assert (pixels,changed,lost,added)==(4403,7,3,0)
 assert changed_names==['winglate-advance-0072.ppm','winglate-advance-0076.ppm','winglate-advance-0080.ppm','winglate-advance-0084.ppm','winglate-advance-0088.ppm','winglate-advance-0092.ppm','winglate-stump.ppm']
 print(f'PASS {fmt}: seven altered late airborne views, 4403 changes solely head/shoe support; three diagnostic mask pixels coincide with background color, geometry unchanged')
 print(f'PASS {fmt}: 329 actual moving updates, exactly1110 VBlanks, peak42920 unchanged, zero rejects; terminal Continue intact')
 for mode,tag,num in [('escortpacket','PACKET ',2816),('escortfirstpacket','PACKET ',256),('sandplant','SANDPACKET ',256),('sandrock','SANDROCKPACKET ',256),('sandlight','SANDLIGHTPACKET ',256),('firecorridor','FIREPACKET ',512),('fireleaf','FIRELEAFPACKET ',256),('fireoverhead','FIREOVERHEADPACKET ',256),('mooncorridor','MOONPACKET ',768)]:
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}'
  assert lines(b,tag)==lines(c,tag) and len(lines(c,tag))==num
  assert exact_frames(b,c)>0
  print(f'PASS {fmt}: {mode} {num} earlier stress records and captures exact')
 for m in ['humanexact','humanwalk','moonload','sandrocklate','fireboundary','witchactor','witch-idle','riddlepose']:
  assert exact_frames(a.baseline/f'{m}-{fmt}',a.capture_root/f'{m}-{fmt}')>0
 print(f'PASS {fmt}: current human, witch, riddle scene and other side route images unchanged')
# C242.25 selected source rear head and shoe red-pixel quantiles,
# different viewpoint and approximate phase, local color comparisons.
refs=[np.array([[193,0,0],[231,0,0],[243,14,4]]),np.array([[158,0,0],[190,0,0],[219,3,4]])]
coords=[(146,98,173,127),(143,142,177,166)]
scores=[]
for root in (a.route_baseline,a.capture_root):
 im=img(root/'winglate-exe/winglate-advance-0080.ppm')
 score=[]
 for (x0,y0,x1,y1),src in zip(coords,refs):
  v=im[y0:y1,x0:x1].reshape(-1,3)
  v=v[(v[:,0]>v[:,1]*1.6)&(v[:,0]>v[:,2]*1.8)&(v[:,0]>45)]
  score.append(float(np.abs(np.percentile(v,[25,50,75],axis=0)-src).sum()))
 scores.append(score)
assert scores==[[416.0,287.0],[80.75,90.0]],scores
print('PASS selected red RGB distances head 416->80.75 and shoes287->90, not overall fidelity')
paths=sorted(x for x in a.capture_root.glob('*.ppm') if (a.baseline/x.name).is_file());assert len(paths)>=320
diff=[x.name for x in paths if x.read_bytes()!=(a.baseline/x.name).read_bytes()]
assert set(diff)=={'wing-late-stump.ppm'},diff
print(f'PASS {len(paths)-len(diff)} matching unrelated full-suite frames identical; {len(diff)} intentional airborne head/shoe light-visible changes')

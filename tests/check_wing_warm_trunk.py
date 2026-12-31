"""Native 6/1/1 golden bark and local light on one existing right trunk."""
from pathlib import Path
import argparse,hashlib,re,tempfile,shutil,subprocess
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','route_baseline','old_off','new_off','old_rider','new_rider'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,required=True)
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,required=True)
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
b,n=files(a.source_baseline),files(a.source_current)
assert set(n)-set(b)=={'wing_warm_bark.h'} and not set(b)-set(n)
assert {k for k in b if b[k]!=n[k]}=={'wing_scene.h'}
s=(a.source_baseline/'wing_scene.h').read_text();t=(a.source_current/'wing_scene.h').read_text()
i=s.index(' uint16_t old=tpage;tpage=wing_page;unsigned light[4][8];');j=s.index(' texture_tint=0;tpage=old;',i)
x=t.index(' int warm=t.x>0&&t.z==4690;');y=t.index(' texture_tint=0;tpage=old;',x)
pre=t[:x].replace('#include "wing_warm_bark.h"\n','').replace(' RECT warm={832,320,64,64};dialog_upload_indexed(&warm,(IndexedTexture)INDEXED_TEXTURE(wing_warm_bark_tex));\n','')
assert s[:i]==pre and s[j:]==t[y:]
# Same geometry calls, exact same existing root and stem positions.
assert re.findall(r'Pos (?:tip|ridge)=.*?;',s[i:j])==re.findall(r'Pos (?:tip|ridge)=.*?;',t[x:y])
assert s[i:j].count('wing_lit_quad(')==t[x:y].count('wing_lit_quad(')==1
assert s[i:j].count('wing_lit_tri(')==t[x:y].count('wing_lit_tri(')==2
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
def extract(path,name):
 z=path.read_text();i=z.index(' '+name+'[');j=z.index('};',i)
 return [int(v,16) for v in re.findall(r'0x[0-9a-fA-F]+',z[i:j])]
pa=extract(a.source_current/'wing_warm_bark.h','wing_warm_bark_tex_palette')
ix=extract(a.source_current/'wing_warm_bark.h','wing_warm_bark_tex_indices')
assert len(pa)==139 and len(ix)==4096 and max(ix)<len(pa) and all(pa[k]!=0 for k in ix)
print('PASS only one existing right trunk material/light and added 64x64 atlas region; prior materials, all geometry, controls exact')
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
 o=a.old_off/f'winglate-{fmt}'/'build';n=a.new_off/f'winglate-{fmt}'/'build'
 early=[];total=0
 for f in sorted(b.glob('*.ppm')):
  x,y,u,v=[img(d/f.name) for d in (b,c,o,n)];assert np.array_equal(u,v),f
  m=np.any(x!=y,axis=2)
  assert not np.any(m&~(np.any(x!=u,axis=2)|np.any(y!=v,axis=2))),f
  if m.any():early.append(f.name);total+=int(m.sum())
 assert early==['wingmodel-advance-168.ppm','wingmodel-advance-176.ppm','wingmodel-advance-184.ppm','wingmodel-limit.ppm'] and total==7989
 print(f'PASS {fmt}: 63 of 67 earlier views exact; four approach views have 7989 changes only selected trunk support, states and pace retained')
 r0=a.route_baseline/f'winglate-{fmt}';r1=a.capture_root/f'winglate-{fmt}'
 o=a.old_off/f'winglate-{fmt}';n=a.new_off/f'winglate-{fmt}'
 ro=a.old_rider/f'winglate-{fmt}';rn=a.new_rider/f'winglate-{fmt}'
 logs=[states(lines(x,'WINGLATE ')) for x in (r0,r1,o,n,ro,rn)]
 assert all(x==logs[0] for x in logs) and len(logs[0])==68
 assert all(x.endswith('drop 0') for x in lines(r1,'WINGLATE '))
 assert lines(r0,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 1110 peak 42384 overflow 0']
 assert lines(r1,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 1110 peak 42728 overflow 0']
 names=[{f.name for f in d.glob('winglate-*.ppm')} for d in (r0,r1,o,n,ro,rn)]
 assert all(x==names[0] for x in names) and len(names[0])==68
 pixels=changed=oldarea=newarea=lost=added=same=visible=0
 for f in sorted(names[0]):
  x,y,u,v,p,q=[img(d/f) for d in (r0,r1,o,n,ro,rn)]
  assert np.array_equal(u,v),f
  m=np.any(x!=y,axis=2);so=np.any(x!=u,axis=2);sn=np.any(y!=v,axis=2)
  assert not np.any(m&~(so|sn)),f
  pixels+=int(m.sum());changed+=int(m.any())
  a0=np.any(x!=p,axis=2);a1=np.any(y!=q,axis=2)
  oldarea+=int(a0.sum());newarea+=int(a1.sum());lost+=int((a0&~a1).sum());added+=int((a1&~a0).sum());same+=int((a0&~a1&np.all(x==y,axis=2)).sum())
  # Rider support: a lost difference mask with identical rendered
  # color is not a visible change. The sole changed pixel is on stump support.
  loss=a0&~a1
  assert not np.any(loss&m&~(so|sn)),f
  visible+=int((loss&m).sum())
 assert (pixels,changed,oldarea,newarea,lost,added,same,visible)==(143404,25,441345,441345,0,0,0,0)
 print(f'PASS {fmt}: 68 late actual views, {changed} intentionally changed, {pixels} changes solely selected trunk support; neutral scenes and all actual gameplay states exact')
 print(f'PASS {fmt}: all 441345 previously visible rider-support pixels retained, no new occlusion')
 print(f'PASS {fmt}: 329 actual moving updates, exactly1110 VBlanks, peak 42384->42728, zero rejects; terminal Continue intact')
 for mode,tag,num in [('escortpacket','PACKET ',2816),('escortfirstpacket','PACKET ',256),('sandplant','SANDPACKET ',256),('sandrock','SANDROCKPACKET ',256),('sandlight','SANDLIGHTPACKET ',256),('firecorridor','FIREPACKET ',512),('fireleaf','FIRELEAFPACKET ',256),('fireoverhead','FIREOVERHEADPACKET ',256),('mooncorridor','MOONPACKET ',768)]:
  b=a.baseline/f'{mode}-{fmt}';c=a.capture_root/f'{mode}-{fmt}'
  assert lines(b,tag)==lines(c,tag) and len(lines(c,tag))==num
  assert exact_frames(b,c)>0
  print(f'PASS {fmt}: {mode} {num} earlier stress records and captures exact')
 for m in ['humanexact','humanwalk','moonload','sandrocklate','fireboundary','witchactor','witch-idle','riddlepose']:
  assert exact_frames(a.baseline/f'{m}-{fmt}',a.capture_root/f'{m}-{fmt}')>0
 print(f'PASS {fmt}: current human, witch, riddle scene and other side route images unchanged')
# C240 warm bark independent source quantiles; different viewpoint and
# estimated location, selected local lighting/material comparisons only.
ref=[np.array([[139,80,0],[174,107,0],[203,132,4]]),np.array([[118,63,0],[137,81,0],[153,96,4]])]
coords=[(252,22,279,52),(240,62,273,88)]
scores=[]
for root in (a.route_baseline,a.capture_root):
 im=img(root/'winglate-exe/winglate-sign.ppm')
 score=[]
 for (x0,y0,x1,y1),source in zip(coords,ref):
  values=np.percentile(im[y0:y1,x0:x1].reshape(-1,3),[25,50,75],axis=0)
  score.append(int(np.abs(values-source).sum()))
 scores.append(score)
assert scores==[[767,596],[122,66]],scores
print('PASS selected source local RGB distances upper warm bark 767->122 and mid warm bark 596->66; not overall fidelity')
paths=sorted(x for x in a.capture_root.glob('*.ppm') if (a.baseline/x.name).is_file());assert len(paths)>=320
diff=[x.name for x in paths if x.read_bytes()!=(a.baseline/x.name).read_bytes()]
assert set(diff)=={'wing-limit.ppm','wing-late-arch.ppm','wing-late-stump.ppm','wing-late-sign.ppm','wing-late-gold.ppm'},diff
print(f'PASS {len(paths)-len(diff)} matching unrelated full-suite frames identical; {len(diff)} intentional warm trunk-visible changes')

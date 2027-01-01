"""Actual native day-tree texture/lighting, support and ordinary controller regression proof."""
if not __debug__:raise SystemExit("Verification requires assertions: do not use -O or PYTHONOPTIMIZE.")
from pathlib import Path
import argparse,hashlib,re
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','current','old_omit','new_omit'):p.add_argument(v,type=Path)
a=p.parse_args()
def sources(d):return {x.name:hashlib.sha256(x.read_bytes()).digest() for x in (d/'src').iterdir() if x.is_file()}
b,n=sources(a.baseline),sources(a.current)
assert n.keys()-b.keys()=={'day_trunk_bark_texture.h'} and not b.keys()-n.keys()
assert {x for x in b if b[x]!=n[x]}=={'day_scene.h'}
s=(a.baseline/'src/day_scene.h').read_text();t=(a.current/'src/day_scene.h').read_text()
i=s.index('static void day_tree(void){');j=s.index('static void day_mush',i)
u=t.index('static __attribute__((noinline)) void day_tree_distant(void){');v=t.index('static void day_mush',u)
d=t[u:t.index('static __attribute__((noinline)) void day_tree_near',u)]
assert d.replace('static __attribute__((noinline)) void day_tree_distant(void){','static void day_tree(void){')==s[i:j]
near=t[t.index('static __attribute__((noinline)) void day_tree_near',u):t.index('/* The late cliff route',u)]
geo=' for(int j=0;j<RINGS-1;j++)'
assert near[:near.index(geo)].replace('static __attribute__((noinline)) void day_tree_near(void){','static void day_tree(void){').replace('tpage=getTPage(2,0,960,0)','tpage=groundpage')==s[i:s.index(geo,i)]
q=t[:u]+s[i:j]+t[v:]
q=q.replace('#include "day_trunk_bark_texture.h"\n','')
u=q.index('/* Load this local tile');v=q.index('static void day_load(void){',u)
q=q[:u]+q[v:]
q=q.replace('day_bark_ready=0;','').replace(' if(!day_bark_ready)day_tree_material_load();\n','')
assert q==s,"all other source and geometry must be unchanged"
call='day_leaf_border();day_tree();day_mush();';neutral='day_leaf_border();day_mush();'
assert s.replace(call,neutral)==(a.old_omit/'src/day_scene.h').read_text()
assert t.replace(call,neutral)==(a.new_omit/'src/day_scene.h').read_text()
assert 'RECT r={960,192,64,64}' in t and 'if(player.z>4000){day_tree_distant();return;}' in t
assert ' if(day_intro_tick&&day_intro_tick<840){day_intro_render();return;}\n if(!day_bark_ready)day_tree_material_load();' in t
print('PASS independent local bark and static color only; all geometry, collision, camera and the distant renderer unchanged; lazy load after riddle scene')
def vals(s,name):
 q=s.split(name+'[')[1].split('};',1)[0].split('{',1)[1]
 return np.array([int(i,16) for i in re.findall('0x[0-9a-fA-F]+',q)],dtype=int)
tex=(a.current/'src/day_trunk_bark_texture.h').read_text()
p=vals(tex,'day_trunk_bark_tex_palette');i=vals(tex,'day_trunk_bark_tex_indices');assert len(p)<=256 and len(i)==4096 and i.max()<len(p) and (p[i]!=0).all()
print(f'PASS 64x64 opaque RGB555 local bark, {len(p)} exact palette words')
def img(p):return np.array(Image.open(p).convert('RGB')).astype(np.int32)
def lines(d,tag):return [x for x in (d/'trace.log').read_text().splitlines() if x.startswith(tag)]
for fmt in ('exe','cue'):
 b,c,o,k=[d/'build'/f'camera-{fmt}' for d in (a.baseline,a.current,a.old_omit,a.new_omit)]
 tags=('PASS ','CAM ','CLIP ')
 for tag in tags:assert lines(b,tag)==lines(c,tag)
 names=[{f.name for f in d.glob('day-*.ppm')} for d in (b,c,o,k)]
 assert all(x==names[0] for x in names) and len(names[0])==23
 changed=total=0
 for f in sorted(names[0]):
  x,y,z,w=[img(d/f)for d in (b,c,o,k)]
  assert np.array_equal(z,w),f
  delta=(x!=y).any(2);support=(x!=z).any(2)|(y!=w).any(2)
  assert not (delta&~support).any(),f
  changed+=int(delta.any());total+=int(delta.sum())
  if fmt=='cue':assert (c/f).read_bytes()==(a.current/'build/camera-exe'/f).read_bytes(),f
 print(f'PASS {fmt} camera: {len(names[0])} matched actual views, {changed} root-local changes ({total} pixels), both actual omissions identical; camera/controller trace unchanged')
 # The introductory three screenshots must not change.
 for f in ['day-riddle-first.ppm','day-riddle-second.ppm','day-riddle-pan.ppm']:
  assert (b/f).read_bytes()==(c/f).read_bytes(),f
 b=(a.baseline/'build'/f'test-{fmt}.log').read_text().splitlines();n=(a.current/'build'/f'test-{fmt}.log').read_text().splitlines()
 old=[x for x in b if x.startswith('PASS ')];new=[x for x in n if x.startswith('PASS ')]
 assert len(old)==len(new)==240 and old==new
 assert [x for x in b if x.startswith('bird ')]==[x for x in n if x.startswith('bird ')]
 print(f'PASS {fmt}: all 240 controls and six bird records exact')
old={x.name:x for x in (a.baseline/'build').glob('*.ppm')}
new={x.name:x for x in (a.current/'build').glob('*.ppm')}
assert len(old)==320 and old.keys()==new.keys()
delta=[]
for x in old:
 b,c=img(old[x]),img(new[x]);d=int(np.any(b!=c,2).sum())
 if d:assert x.startswith('day-'),x;delta.append((x,d))
 assert np.array_equal(c,img(a.current/'build/full-exe/build'/x)),x
print('PASS full suite: 320 frames,',len(delta),'day-only changes',sum(d for x,d in delta),'pixels; remaining byte-identical; EXE/CUE exact')
# Different viewpoints mean these are local colour comparisons, not general fidelity.
refs=[
 ('day-initial',(35,30,70,65),[[26,9,0],[37,14,0],[47,21,1],[55,27,3],[65,32,5]]),
 ('day-gem',(70,15,120,50),[[45,43,0],[58,58,2],[71,73,4],[80,81,7],[86,88,10]]),
 ('day-gem',(120,10,180,35),[[36,16,0],[44,20,1],[51,34,3],[63,53,5],[71,66,7]])]
for j,(tag,box,ref) in enumerate(refs):
 vals=[]
 for root in (a.baseline,a.current):
  x=img(root/'build/camera-cue'/f'{tag}.ppm');l,u,r,v=box
  q=np.percentile(x[u:v,l:r].reshape(-1,3),[10,25,50,75,90],axis=0).astype(int);vals.append(int(abs(q-np.array(ref)).sum()))
 if j==0:assert vals[1]<vals[0]
 print(f'Local color sample {tag} {box}: source percentile distance {vals[0]} → {vals[1]} (different view; not a whole-scene metric)')

"""Actual native woodland trail texture, local visual support and control regressions."""
if not __debug__:raise SystemExit("Verification requires Python assertions; remove -O and PYTHONOPTIMIZE.")
from pathlib import Path
import argparse,hashlib,re
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','current','old_omit','new_omit'):p.add_argument(v,type=Path)
a=p.parse_args()
def sources(d):return {x.name:hashlib.sha256(x.read_bytes()).digest() for x in (d/'src').iterdir() if x.is_file()}
b,n=sources(a.baseline),sources(a.current)
assert n.keys()-b.keys()=={'wing_trail_texture.h'} and not b.keys()-n.keys()
assert {x for x in b if b[x]!=n[x]}=={'wing_scene.h'}
s=(a.baseline/'src/wing_scene.h').read_text();t=(a.current/'src/wing_scene.h').read_text()
q=t.replace('#include "wing_trail_texture.h"\n','').replace(' RECT trail={640,384,128,64},trail_entry={768,384,128,64};\n dialog_upload_indexed(&trail,(IndexedTexture)INDEXED_TEXTURE(wing_trail));\n dialog_upload_indexed(&trail_entry,(IndexedTexture)INDEXED_TEXTURE(wing_trail_entry));\n','')
i=q.index('/* C207.5--208.5 and C212 show a warm, rutted woodland strip');j=q.index('static void wing_floor_draw(void){',i)
q=(q[:i]+q[j:]).replace(' if(!wing_tutorial&&player.z<3000){wing_floor_draw_path();return;}\n','')
assert q==s,"all other source and legacy floor renderer unchanged"
assert 'if(z>=640&&z<2400&&(i==2||i==3))' in t
assert 'entry=z==640,exit=z==2240,v0=exit?191:128,v1=exit?128:191' in t
# Omit precisely the native path cells, retaining all other ground
# geometry, texture uploads and every other object.
i=s.index('static void wing_floor_draw(void){');j=s.index('static void wing_tree_draw',i)
q=s[i:j].replace('   wing_lit_quad((Pos){x,0,z}', '   if(!wing_tutorial&&player.z<3000&&z>=640&&z<2400&&(i==2||i==3))continue;\n   wing_lit_quad((Pos){x,0,z}',1)
assert s[:i]+q+s[j:]==(a.old_omit/'src/wing_scene.h').read_text()
i=t.index('static __attribute__((noinline)) void wing_floor_draw_path(void){');j=t.index('static void wing_floor_draw(void){',i)
q=t[i:j];u=q.index('   if(z>=640');v=q.index('   }else',u)
q=q[:u]+'   if(z>=640&&z<2400&&(i==2||i==3))continue;\n'+q[v+len('   }else\n'):]
assert t[:i]+q+t[j:]==(a.new_omit/'src/wing_scene.h').read_text()
print("PASS only local trail texture, centre-floor tint and entry/exit render selection added; all other source, original floor geometry, camera and collision unchanged")
def vals(s,name):
 q=s.split(name+'[')[1].split('};',1)[0].split('{',1)[1]
 return np.array([int(i,16) for i in re.findall('0x[0-9a-fA-F]+',q)],dtype=int)
gsrc=(a.baseline/'src/wing_textures.h').read_text()
g=vals(gsrc,'wing_atlas_upper_palette')[vals(gsrc,'wing_atlas_upper_indices')].reshape(64,128);g=np.tile(g[:,:64],(1,2))
tex=(a.current/'src/wing_trail_texture.h').read_text()
def decode(name):
 p=vals(tex,name+'_palette');i=vals(tex,name+'_indices')
 assert len(p)==256 and len(i)==8192 and i.max()<len(p)
 v=p[i].reshape(64,128);assert np.all(v!=0);return v
normal,entry=decode('wing_trail'),decode('wing_trail_entry')
assert np.array_equal(entry[0],g[0])
assert all(np.array_equal(x[:,:4],g[:,:4]) and np.array_equal(x[:,-4:],g[:,-4:]) for x in [normal,entry])
def rgb(x):return np.stack([x&31,(x>>5)&31,(x>>10)&31],axis=-1)
assert abs(rgb(entry[-1])-rgb(normal[0])).max()<=2 and abs(rgb(entry[-1])-rgb(normal[-1])).max()<=2 and abs(rgb(normal[0])-rgb(normal[-1])).max()<=1
print('PASS two independent opaque RGB555 indexed pages of 8192 words each; green entry row and both 4-pixel borders exact, transition seam at most 2 five-bit channel levels')
def img(p):return np.array(Image.open(p).convert('RGB')).astype(np.int32)
def lines(d,tag):return [x for x in (d/'trace.log').read_text().splitlines() if x.startswith(tag)]
for fmt in ('exe','cue'):
 for mode,num,changes,pixels in [('wingcrest',80,0,0),('wingmodel',67,23,200155),('winglate',68,0,0)]:
  b,c,o,k=[d/'build'/f'{mode}-{fmt}' for d in (a.baseline,a.current,a.old_omit,a.new_omit)]
  tag=mode.upper()+' ';ts=[lines(d,tag) for d in (b,c,o,k)]
  assert all(len(tr)==num for tr in ts)
  assert all([x.split(' packetbytes ')[0] for x in tr]==[x.split(' packetbytes ')[0] for x in ts[0]] for tr in ts)
  assert all(x.endswith('drop 0')for x in ts[1])
  names=[{f.name for f in d.glob(f'{mode}-*.ppm')}for d in (b,c,o,k)]
  assert all(s==names[0] for s in names) and len(names[0])==num
  changed=total=0
  for f in sorted(names[0]):
   x,y,z,w=[img(d/f)for d in (b,c,o,k)]
   assert np.array_equal(z,w),f
   delta=np.any(x!=y,2);support=np.any(x!=z,2)|np.any(y!=w,2)
   assert not (delta&~support).any(),f
   changed+=int(delta.any());total+=int(delta.sum())
   if fmt=='cue':assert (c/f).read_bytes()==(a.current/'build'/f'{mode}-exe'/f).read_bytes()
  assert (changed,total)==(changes,pixels)
  print(f'PASS {fmt} {mode}: {num} matched actual views, {changed} trail-only changes ({total} pixels), both actual omission backgrounds identical and guest states exact')
  assert lines(c,'WINGBENCH ')==['WINGBENCH idle 600 VBlanks updates 200 peak 40464 overflow 0']
  if mode!='wingcrest':assert lines(c,'WINGSTRESS ')==['WINGSTRESS 186 sampled advance updates, peak 44540 overflow 0']
  if mode=='winglate':assert lines(c,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 940 peak 42164 overflow 0']
 print(f'PASS {fmt}: all 80 tutorial and 68 late screenshots exact; idle 200/600, late 329 updates 931→940 VBlanks, zero dropped packets')
 for mode in ('left','right','jump'):
  b=a.baseline/'build'/f'edge-{mode}-{fmt}';c=a.current/'build'/f'edge-{mode}-{fmt}'
  assert lines(b,'EDGE ')==lines(c,'EDGE ') and len(lines(c,'EDGE '))==562
  assert any('hp 5 finish 1 z 7900' in x for x in lines(c,'EDGEBENCH '))
 print(f'PASS {fmt}: 1686 actual lateral route updates exact, collision correction retained')
# Fixed local source quantile indicators from C207.5/C208 and held-out
# C212. Different viewpoints and surface lighting; not a whole-scene
# fidelity metric or assertion about the exact original path coordinates.
refs=[
 ('056',(190,160,230,190),[[0,0,0],[1,1,0],[11,12,0],[32,42,2],[56,61,9]],(181,161)),
 ('064',(185,165,216,190),[[1,0,0],[3,0,0],[12,2,0],[28,9,0],[41,17,3]],(306,44)),
 ('096',(180,160,220,190),[[9,0,0],[19,2,0],[35,9,0],[54,23,5],[76,46,17]],(237,72))]
for tag,box,ref,expect in refs:
 vals=[];warm=[]
 for root in (a.baseline,a.current):
  x=img(root/'build/wingmodel-cue'/f'wingmodel-advance-{tag}.ppm')
  l,u,r,v=box;q=x[u:v,l:r].reshape(-1,3)
  p=np.percentile(q,[10,25,50,75,90],axis=0).astype(int);vals.append(int(abs(p-np.array(ref)).sum()))
  warm.append(float(np.mean((q[:,0]>q[:,1]*1.18)&(q[:,1]>q[:,2]*1.2)&(q[:,0]>12))))
 assert tuple(vals)==expect,(tag,vals)
 print(f'PASS {tag}: local source RGB distance {vals[0]}→{vals[1]}; warm pixel fraction {warm[0]:.3f}→{warm[1]:.3f}')
for fmt in ('exe','cue'):
 b=(a.baseline/'build'/f'test-{fmt}.log').read_text().splitlines()
 n=(a.current/'build'/f'test-{fmt}.log').read_text().splitlines()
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
 if d:assert x.startswith('wing-'),x;delta.append((x,d))
 assert np.array_equal(c,img(a.current/'build/full-exe/build'/x))
print('PASS full suite: 320 frames,',len(delta),'wing-only changes',sum(d for x,d in delta),'pixels; remaining byte-identical; EXE/CUE exact')

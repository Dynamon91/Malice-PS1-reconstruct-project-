"""Actual native woodland smoke texture, local visual support and control regressions."""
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
assert n.keys()-b.keys()=={'wing_smoke_texture.h'} and not b.keys()-n.keys()
assert {x for x in b if b[x]!=n[x]}=={'wing_scene.h'}
s=(a.baseline/'src/wing_scene.h').read_text();t=(a.current/'src/wing_scene.h').read_text()
q=t.replace('#include "wing_smoke_texture.h"\n','').replace(' RECT smoke={896,384,64,64};dialog_upload_indexed(&smoke,(IndexedTexture)INDEXED_TEXTURE(wing_smoke));\n','')
i=q.index('/* C208: billowing');j=q.index('static void wing_dust_draw(void){',i)
q=(q[:i]+q[j:]).replace(' if(player.z>=640&&player.z<2640){wing_smoke_draw();return;}\n','')
assert q==s,"all other source and legacy dust renderer unchanged"
assert 'setSemiTrans(p,1)' in t and 'getTPage(2,0,896,256)' in t
assert 'for(int i=0;i<6;i++)' in t
line=' if(wing_tutorial||wing_finish||player.z<250)return;\n'
assert s.replace(line,line+' if(player.z>=640&&player.z<2640)return;\n')==(a.old_omit/'src/wing_scene.h').read_text()
assert t.replace(' if(player.z>=640&&player.z<2640){wing_smoke_draw();return;}\n',' if(player.z>=640&&player.z<2640)return;\n')==(a.new_omit/'src/wing_scene.h').read_text()
print("PASS only local smoke renderer and texture added; all other source, original geometry, camera and collision unchanged")
def vals(s,name):
 q=s.split(name+'[')[1].split('};',1)[0].split('{',1)[1]
 return np.array([int(i,16) for i in re.findall('0x[0-9a-fA-F]+',q)],dtype=int)
tex=(a.current/'src/wing_smoke_texture.h').read_text()
p=vals(tex,'wing_smoke_palette');i=vals(tex,'wing_smoke_indices')
assert len(p)==27 and len(i)==4096 and i.max()<len(p)
v=p[i];assert (v!=0).sum()==1952 and np.all(v[v!=0]&0x8000)
print("PASS native indexed 64x64 STP smoke sprite: 1952 nontransparent words, all with STP; transparent remainder")
def img(p):return np.array(Image.open(p).convert('RGB')).astype(np.int32)
def lines(d,tag):return [x for x in (d/'trace.log').read_text().splitlines() if x.startswith(tag)]
for fmt in ('exe','cue'):
 for mode,num,changes,pixels in [('wingcrest',80,0,0),('wingmodel',67,None,None),('winglate',68,0,0)]:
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
  if changes is not None:assert (changed,total)==(changes,pixels)
  else:assert changed>0 and total>0
  print(f'PASS {fmt} {mode}: {num} matched actual views, {changed} smoke-only changes ({total} pixels), both actual omission backgrounds identical and guest states exact')
  assert lines(c,'WINGBENCH ')==['WINGBENCH idle 600 VBlanks updates 200 peak 40464 overflow 0']
  if mode!='wingcrest':assert lines(c,'WINGSTRESS ')==['WINGSTRESS 186 sampled advance updates, peak 44508 overflow 0']
  if mode=='winglate':assert lines(c,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 940 peak 42164 overflow 0']
 print(f'PASS {fmt}: all 80 tutorial and 68 late screenshots exact; idle 200/600, late 329 updates 940→940 VBlanks, zero dropped packets')
 for mode in ('left','right','jump'):
  b=a.baseline/'build'/f'edge-{mode}-{fmt}';c=a.current/'build'/f'edge-{mode}-{fmt}'
  assert lines(b,'EDGE ')==lines(c,'EDGE ') and len(lines(c,'EDGE '))==562
  assert any('hp 5 finish 1 z 7900' in x for x in lines(c,'EDGEBENCH '))
 print(f'PASS {fmt}: 1686 actual lateral route updates exact, collision correction retained')
# Local color masks use actual paired native omission backgrounds.
# Source masks contain some ground pixels, hence numbers are indicative
# appearance checks, not exact original alpha/geometry or global fidelity.
refs=[
 ('064','tan',[[33,26,3],[41,34,8],[54,47,17],[74,67,30],[89,84,41]]),
 ('088','green',[[0,23,0],[1,28,0],[5,40,4],[18,58,12],[35,76,28]]),
 ('096','green',None)]
for tag,kind,ref in refs:
 stats=[]
 for root,omit in ((a.baseline,a.old_omit),(a.current,a.new_omit)):
  fn=f'wingmodel-advance-{tag}.ppm';x=img(root/'build/wingmodel-cue'/fn);y=img(omit/'build/wingmodel-cue'/fn)
  d=(x!=y).any(2);r,g,b=x.transpose(2,0,1)
  mask=d&((r>25)&(g>20)&(r>=.9*g)&(r<1.65*g)&(g>b*1.3) if kind=='tan' else (g>20)&(g>r*1.2)&(g>b*1.1))
  yy,xx=np.where(mask);count=int(mask.sum());q=np.percentile(x[mask],[10,25,50,75,90],axis=0).astype(int) if count else None
  bbox=(int(xx.max()-xx.min()+1),int(yy.max()-yy.min()+1)) if count else (0,0)
  dist=int(abs(q-np.array(ref)).sum()) if count and ref else None
  stats.append((count,bbox,q.tolist() if count else None,dist))
 assert stats[1][0]>stats[0][0],stats
 if ref and stats[0][3] is not None:assert stats[1][3]<stats[0][3],stats
 print(f'PASS local {tag} {kind}: count, bbox, RGB quantiles, source distance {stats[0]} → {stats[1]}')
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

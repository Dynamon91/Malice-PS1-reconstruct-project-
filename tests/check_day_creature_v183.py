"""Actual native creature local visual proof and regression."""
if not __debug__:raise SystemExit("Assertions required.")
from pathlib import Path
import argparse,hashlib,re
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','current','old_omit','new_omit'):p.add_argument(v,type=Path)
a=p.parse_args()
def sources(d):return {x.name:hashlib.sha256(x.read_bytes()).digest() for x in (d/'src').iterdir()if x.is_file()}
b,n=sources(a.baseline),sources(a.current)
assert n.keys()==b.keys() and {x for x in b if b[x]!=n[x]}=={'day_scene.h'}
s=(a.baseline/'src/day_scene.h').read_text();t=(a.current/'src/day_scene.h').read_text()
i=s.index('static void day_creature(void){');j=s.index('/* Four distinct silhouettes.',i)
u=t.index('static __attribute__((noinline)) void day_creature_distant(void){');v=t.index('/* Four distinct silhouettes.',u)
assert t[:u]+s[i:j]+t[v:]==s
assert t[u:t.index('/* C590.0--591.2:',u)].replace('static __attribute__((noinline)) void day_creature_distant(void){','static void day_creature(void){')==s[i:j]
assert 'if(player.z>1800){day_creature_distant();return;}' in t
assert s.replace('day_creature();day_foe_draw();','day_foe_draw();')==(a.old_omit/'src/day_scene.h').read_text()
assert t.replace('day_creature();day_foe_draw();','day_foe_draw();')==(a.new_omit/'src/day_scene.h').read_text()
print('PASS only local creature rendering altered; all attack/AI, player geometry, collision and distant renderer unchanged')
def img(p):return np.array(Image.open(p).convert('RGB'))
def trace(d):return [re.sub(r' packetbytes \d+','',x)for x in (d/'trace.log').read_text().splitlines()if x.startswith('CREATURE ')]
for f in ('exe','cue'):
 for mode,num,changed0,pixels in [('creature',42,35,11214),('creature-orbit',19,18,13284)]:
  b,c,o,k=[d/'build'/f'{mode}-{f}' for d in (a.baseline,a.current,a.old_omit,a.new_omit)]
  assert len(trace(c))==num and trace(c)==trace(b) and all(x.endswith('drop 0')for x in trace(c))
  names=[{x.name for x in d.glob('creature-*.ppm')}for d in [b,c,o,k]]
  assert all(x==names[0]for x in names)and len(names[0])==num
  changed=total=0
  for name in sorted(names[0]):
   x,y,z,w=[img(d/name)for d in (b,c,o,k)]
   assert np.array_equal(z,w),name
   delta=(x!=y).any(2);sup=(x!=z).any(2)|(y!=w).any(2)
   assert not (delta&~sup).any(),name
   changed+=int(delta.any());total+=int(delta.sum())
   if f=='cue':assert (c/name).read_bytes()==(a.current/'build'/f'{mode}-exe'/name).read_bytes()
  assert (changed,total)==(changed0,pixels)
  print(f'PASS {f} {mode}: {num} views, {changed} creature-only changes ({total} pixels), actual omissions identical, all guest states and zero drops exact')
 b=(a.baseline/'build'/f'test-{f}.log').read_text().splitlines();c=(a.current/'build'/f'test-{f}.log').read_text().splitlines()
 assert len([x for x in c if x.startswith('PASS ')])==240
 assert [x for x in b if x.startswith(('PASS ','bird '))]==[x for x in c if x.startswith(('PASS ','bird '))]
 print(f'PASS {f}: all 240 controls and six bird records exact')
old={x.name:x for x in (a.baseline/'build').glob('*.ppm')};new={x.name:x for x in (a.current/'build').glob('*.ppm')}
assert len(old)==320 and old.keys()==new.keys()
delta=[]
for x in old:
 b,c=img(old[x]),img(new[x]);num=int(np.any(b!=c,2).sum())
 if num:assert x.startswith('day-'),x;delta.append((x,num))
 assert np.array_equal(c,img(a.current/'build/full-exe/build'/x)),x
print('PASS full suite: 320 frames,',len(delta),'day-only changes',sum(d for x,d in delta),'pixels; remaining byte-identical; EXE/CUE exact')

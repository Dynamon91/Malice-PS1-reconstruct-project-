"""Actual native response: local visual support and guest-state proof."""
if not __debug__:raise SystemExit("Assertions required.")
from pathlib import Path
import argparse,hashlib,re
import numpy as np
from PIL import Image
from scipy.ndimage import label
p=argparse.ArgumentParser()
for v in ('baseline','current','old_omit','new_omit'):p.add_argument(v,type=Path)
a=p.parse_args()
def sources(d):return {x.name:hashlib.sha256(x.read_bytes()).digest()for x in (d/'src').iterdir()if x.is_file()}
b,n=sources(a.baseline),sources(a.current)
assert n.keys()==b.keys() and {x for x in b if b[x]!=n[x]}=={'day_scene.h'}
s=(a.baseline/'src/day_scene.h').read_text();t=(a.current/'src/day_scene.h').read_text()
q=t.replace('\nstatic int day_enemy_visual_dir;','').replace('day_enemy_visual_dir=0;','')
i=q.index('  // A render-only departure direction');j=q.index('\n }',i);q=q[:i]+q[j+1:]
i=q.index('/* C591.0--592.8 shows');j=q.index('static __attribute__((noinline)) void day_creature_near(void){',i)
q=q[:i]+q[j:]
q=q.replace(' int age=28-day_enemy_timer;\n if(day_enemy&&age>=5){day_green_response(age);return;}\n','').replace(' if(day_enemy)day_contact_flash(x,y,z,age);\n','')
assert q==s,"all other source and previously validated attack/gameplay unchanged"
assert 'day_hit++;day_enemy=1;day_enemy_timer=28;' in t
assert 'if(day_enemy&&age>=5){day_green_response(age);return;}' in t
assert s.replace('day_creature();day_foe_draw();','day_foe_draw();')==(a.old_omit/'src/day_scene.h').read_text()
assert t.replace('day_creature();day_foe_draw();','day_foe_draw();')==(a.new_omit/'src/day_scene.h').read_text()
print('PASS existing accepted-hit timer and reset retained; new render-only direction, flash and green form only; no new collider, pickup, AI or trigger')
def img(p):return np.array(Image.open(p).convert('RGB'))
def trace(d):return [re.sub(r' packetbytes \d+','',x)for x in (d/'trace.log').read_text().splitlines()if x.startswith('CREATURE ')]
for f in ('exe','cue'):
 b,c,o,k=[d/'build'/f'response-{f}' for d in (a.baseline,a.current,a.old_omit,a.new_omit)]
 assert len(trace(c))==75 and trace(c)==trace(b) and all(x.endswith('drop 0')for x in trace(c))
 names=[{x.name for x in d.glob('creature-*.ppm')}for d in [b,c,o,k]]
 assert all(x==names[0]for x in names)and len(names[0])==75
 changed=total=0
 for name in sorted(names[0]):
  x,y,z,w=[img(d/name)for d in (b,c,o,k)]
  assert np.array_equal(z,w),name
  delta=(x!=y).any(2);sup=(x!=z).any(2)|(y!=w).any(2)
  assert not (delta&~sup).any(),name
  if delta.any():assert name.startswith(('creature-hit-','creature-quake-')),name
  changed+=int(delta.any());total+=int(delta.sum())
  if f=='cue':assert (c/name).read_bytes()==(a.current/'build/response-exe'/name).read_bytes()
 assert(changed,total)==(56,109539)
 print(f'PASS {f}: 75 matched actual views, {changed} response-only changes {total} pixels; neutral actual backgrounds, all guest states and zero drops exact')
 b=(a.baseline/'build'/f'test-{f}.log').read_text().splitlines();c=(a.current/'build'/f'test-{f}.log').read_text().splitlines()
 assert len([x for x in c if x.startswith('PASS ')])==240
 assert [x for x in b if x.startswith(('PASS ','bird '))]==[x for x in c if x.startswith(('PASS ','bird '))]
 print(f'PASS {f}: all 240 controls and six bird records exact')
old={x.name:x for x in (a.baseline/'build').glob('*.ppm')};new={x.name:x for x in (a.current/'build').glob('*.ppm')}
assert len(old)==320 and old.keys()==new.keys()
delta=[]
for x in old:
 b,c=img(old[x]),img(new[x]);num=int(np.any(b!=c,2).sum())
 if num:assert x in ('day-quake.ppm','day-slash.ppm'),x;delta.append((x,num))
 assert np.array_equal(c,img(a.current/'build/full-exe/build'/x)),x
print('PASS full suite: 320 frames,',len(delta),'attack-only changes',sum(d for x,d in delta),'pixels; remaining byte-identical; EXE/CUE exact')
# Bright body sample from the archived Borman screen, not proof of
# whole-scene fidelity. Native masks include the green fragment visible
# in the differing camera angle. Captures demonstrate rise and fall.
ref=np.array([[14,246,8],[22,255,9],[34,255,11],[44,255,18],[51,255,31]])
for t,want in [(13,106),(22,106),(25,81)]:
 im=img(a.current/'build/response-cue'/f'creature-hit-{t:03}.ppm');r,g,b=im.astype(int).transpose(2,0,1);m=(g>=175)&(g>2*r)&(g>2*b);lab,n=label(m);sizes=np.bincount(lab.ravel());sizes[0]=0;k=int(np.argmax(sizes));q=np.percentile(im[lab==k],[10,25,50,75,90],axis=0).astype(int);dist=int(abs(q-ref).sum())
 assert dist==want
 yy,xx=np.where(lab==k);print(f'PASS local {t}: green region {len(xx)}px, bbox {xx.min()},{yy.min()}..{xx.max()},{yy.max()}, source colour distance {dist}; different viewpoints')

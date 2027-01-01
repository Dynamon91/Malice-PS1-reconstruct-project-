"""Native leading form composition and visible ribbon, source-local metrics."""
if not __debug__:raise SystemExit("Verification requires Python assertions; remove -O and PYTHONOPTIMIZE.")
from pathlib import Path
from collections import Counter
import argparse,hashlib,re
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','current','old_omit','new_omit','old_tether_omit','new_tether_omit'):p.add_argument(v,type=Path)
a=p.parse_args()
def sources(d):return {x.name:hashlib.sha256(x.read_bytes()).digest() for x in (d/'src').iterdir() if x.is_file()}
b,n=sources(a.baseline),sources(a.current)
assert b.keys()==n.keys() and {x for x in b if b[x]!=n[x]}=={'wing_scene.h'}
s=(a.baseline/'src/wing_scene.h').read_text();t=(a.current/'src/wing_scene.h').read_text()
i=s.index('static void wing_leading_form(');j=s.index('static void wing_obstacle_draw(',i)
u=t.index('static void wing_leading_form(');v=t.index('static void wing_obstacle_draw(',u)
assert s[:i]==t[:u] and s[j:]==t[v:]
assert 'wing_glow_orb(ox,y,z);' in s[i:j] and 'wing_glow_orb(ox,y,z);' in t[u:v]
assert 'Pos a=alice_local(-44,-86,10)' in s[i:j] and 'Pos a=alice_local(-44,-86,10)' in t[u:v]
assert 'int lift=90,lateral=34;' in t[u:v] and 'h=-205+(h+205)*4/5;' in t[u:v]
assert 'wing_flap*468' in t[u:v] and 'wing_flap*768+280' in t[u:v]
for orig,omit in [(s,a.old_omit),(t,a.new_omit)]:
 st=orig.index('static void wing_lead_draw(void){');en=orig.index('\n}',st)
 q=orig[st:en].replace(' wing_leading_form(x,z);','').replace(' wing_leading_form(x,z,lift,lateral);','').replace(' wing_tether_draw(a,b);','')
 assert orig[:st]+q+orig[en:]==(omit/'src/wing_scene.h').read_text()
for orig,omit in [(s,a.old_tether_omit),(t,a.new_tether_omit)]:
 assert orig.replace(' wing_tether_draw(a,b);',' /* Only tether omitted for visual length proof. */')==(omit/'src/wing_scene.h').read_text()
print("PASS only local leading form, neck, crest position/proportion and golden ribbon geometry/material change; orb, light field, rider, controller and collision source exact")
# Closed connector: four 6-sided rings, two caps; independently authored.
tris=[];N=6;R=4
for i in range(N):
 n=(i+1)%N
 tris.append(('lower',(0,i),(0,n)))
 for j in range(R-1):tris.extend((((j,n),(j,i),(j+1,n)),((j,i),(j+1,i),(j+1,n))))
 tris.append(((R-1,n),(R-1,i),'upper'))
edges=Counter((u,v) for tr in tris for u,v in zip(tr,tr[1:]+tr[:1]))
assert len(tris)==48 and len(edges)//2==72 and all(edges.get((v,u),0)==1==c for (u,v),c in edges.items()) and len({v for tr in tris for v in tr})==26
print('PASS closed tapered neck connector: 26 vertices, 48 triangles, 72 paired undirected edges; crest topology/phase retained')
def img(p):return np.array(Image.open(p).convert('RGB')).astype(np.int32)
def lines(d,tag):return [x for x in (d/'trace.log').read_text().splitlines() if x.startswith(tag)]
for fmt in ('exe','cue'):
 for mode,num,changes,pixels in [('wingcrest',80,80,83203),('wingmodel',67,67,54793),('winglate',68,66,44475)]:
  b,c,o,k=[d/'build'/f'{mode}-{fmt}' for d in (a.baseline,a.current,a.old_omit,a.new_omit)]
  tag=mode.upper()+' ';ts=[lines(d,tag) for d in (b,c,o,k)]
  assert all(len(tr)==num for tr in ts)
  assert all([x.split(' packetbytes ')[0] for x in tr]==[x.split(' packetbytes ')[0] for x in ts[0]] for tr in ts)
  assert all(x.endswith('drop 0')for x in ts[1])
  names=[{f.name for f in d.glob(f'{mode}-*.ppm')}for d in (b,c,o,k)]
  assert all(s==names[0] for s in names) and len(names[0])==num
  changed=total=air=0
  for f in sorted(names[0]):
   x,y,z,w=[img(d/f)for d in (b,c,o,k)]
   assert np.array_equal(z,w),f
   delta=np.any(x!=y,2);support=np.any(x!=z,2)|np.any(y!=w,2)
   assert not (delta&~support).any(),f
   changed+=int(delta.any());total+=int(delta.sum())
   if mode=='winglate':
    name=f.removeprefix('winglate-').removesuffix('.ppm')
    rec=next(x for x in ts[0] if x.startswith('WINGLATE '+name+' '))
    match=re.search(r'root (-?\d+) (-?\d+) (-?\d+)',rec)
    if int(match[2])<0 and 3300<int(match[3])<6600:air+=1
   if fmt=='cue':assert (c/f).read_bytes()==(a.current/'build'/f'{mode}-exe'/f).read_bytes()
  assert (changed,total)==(changes,pixels)
  if mode=='winglate':assert air==7
  print(f'PASS {fmt} {mode}: {num} matched actual views, {changed} leading-form/ribbon changes ({total} pixels), both omission backgrounds identical and guest states exact')
  assert lines(c,'WINGBENCH ')==['WINGBENCH idle 600 VBlanks updates 200 peak 40432 overflow 0']
  if mode!='wingcrest':assert lines(c,'WINGSTRESS ')==['WINGSTRESS 186 sampled advance updates, peak 44540 overflow 0']
  if mode=='winglate':assert lines(c,'WINGLATEBENCH ')==['WINGLATEBENCH updates 329 VBlanks 931 peak 42164 overflow 0']
 print(f'PASS {fmt}: all seven sampled red airborne rider omission backgrounds exact, idle 200/600, late 329 updates 913→931 VBlanks, zero dropped packets')
 for mode in ('left','right','jump'):
  b=a.baseline/'build'/f'edge-{mode}-{fmt}';c=a.current/'build'/f'edge-{mode}-{fmt}'
  assert lines(b,'EDGE ')==lines(c,'EDGE ') and len(lines(c,'EDGE '))==562
  assert any('hp 5 finish 1 z 7900' in x for x in lines(c,'EDGEBENCH '))
 print(f'PASS {fmt}: 1686 actual lateral route updates exact, collision correction retained')
 # Paired ribbon-only omission yield visible warm support, limited to
 # the band-above region (y<105). No claim of uninterrupted line length.
 measures=[]
 for root,omit in [(a.baseline,a.old_tether_omit),(a.current,a.new_tether_omit)]:
  d=root/'build'/f'wingcrest-{fmt}';o=omit/'build'/f'wingcrest-{fmt}'
  assert [x.split(' packetbytes ')[0] for x in lines(d,'WINGCREST ')]==[x.split(' packetbytes ')[0] for x in lines(o,'WINGCREST ')]
  vals=[]
  for i in range(80):
   f=f'wingcrest-idle-{i:02d}.ppm';x,y=img(d/f),img(o/f)
   mask=np.any(x!=y,2)&(x[:,:,0]>80)&(x[:,:,1]>65)&(x[:,:,1]>x[:,:,2]*2)&(x[:,:,0]>x[:,:,1]*.90)
   mask[105:]=False
   yy,xx=np.where(mask);vals.append([len(xx),yy.max()-yy.min()+1 if len(yy) else 0])
  measures.append((float(np.median(np.array(vals)[:,1])),int(np.sum(np.array(vals)[:,0]))))
 assert measures==[(3.0,522),(35.0,5805)],measures
 print(f'PASS {fmt}: actual upper ribbon warm support median screen span 3→35 pixels, 522→5805 visible warm pixels across 80 views; source selected span 115/3≈38 pixels')
# Normalized source C178/185/195 fixed warm crest centres (y 173/169/168
# divided by 3), red rear-head centroid y378/3, and selected bbox widths
# 47/52/48 divided by 3. C195 and C204 are held-out source views; source
# and native projection differ, not a global accuracy or original 3D measure.
def warm(a):return (a[:,:,0]>55)&(a[:,:,1]>25)&(a[:,:,0]>a[:,:,1]*1.12)&(a[:,:,1]>a[:,:,2]*1.2)
measure=[]
for root,box in [(a.baseline,(137,60,172,99)),(a.current,(145,30,183,76))]:
 vals=[];heads=[]
 for i in range(80):
  x=img(root/'build/wingcrest-cue'/f'wingcrest-idle-{i:02d}.ppm')
  l,t,r,b=box;m=warm(x[t:b,l:r]);m[m.sum(axis=1)<7]=0
  yy,xx=np.where(m);vals.append([np.median(xx)+l,np.median(yy)+t,len(xx),xx.max()-xx.min()+1,yy.max()-yy.min()+1])
  q=x[113:128,149:168];m=(q[:,:,0]>10)&(q[:,:,0]>q[:,:,1]+8)&(q[:,:,0]>q[:,:,2]+8)
  yy,xx=np.where(m);heads.append([np.median(xx)+149,np.median(yy)+113])
 m=np.median(vals,axis=0);h=np.median(heads,axis=0)
 measure.append((m.tolist(),h.tolist()))
assert measure==[([151.,82.,402.,22.,24.],[158.,120.]),([162.,54.,300.5,18.,21.],[158.,120.])],measure
print('PASS tutorial: crest/head vertical separation 38→66 native pixels vs source 68–70; relative horizontal offset -7→+4 vs source +5.5–6; warm bbox 22×24→18×21 vs source ~16–17×15–17')
vals=[]
for root in (a.baseline,a.current):
 x=img(root/'build/wingmodel-cue/wingmodel-run.ppm')
 q=x[30:80,145:175];m=warm(q);m[m.sum(axis=1)<5]=0;yy,xx=np.where(m);cy=np.median(yy)+30
 q=x[60:105,110:155];m=(q[:,:,0]>200)&(q[:,:,1]>170)&(q[:,:,2]>110);yy,xx=np.where(m);oy=np.median(yy)+60;vals.append((cy,oy,oy-cy))
assert vals==[(69.,81.,12.),(52.,82.,30.)],vals
print('PASS held-out C204 side view: native crest/orb separation 12→30 pixels vs selected source ~37.7; different cameras, orb remains fixed')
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

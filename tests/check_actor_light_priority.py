"""Model-priority local lighting: bounded packet colours, real visuals and preserved controls."""
from pathlib import Path
import argparse,hashlib,re
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','off','human_off'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v100/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--guard-baseline',type=Path,default=Path('release/model-priority/actor-light-v2'))
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(old)==set(new) and {k for k in old if old[k]!=new[k]}=={'alice_model.h','escort_scene.h','moon_scene.h','fire_scene.h'}
s=(a.source_baseline/'alice_model.h').read_text();n=(a.source_current/'alice_model.h').read_text()
assert n.startswith(s) and 'static void alice_draw_lit(unsigned light)' in n[len(s):]
tail=n[len(s):]
assert 'unsigned char *start=next;\n alice_draw();' in tail and 'if(day_hurt_timer&&(day_hurt_timer&4))return;' in tail
assert 'for(unsigned char *p=start;(unsigned)(next-p)>=8u;)' in tail
assert 'if(len<8||len>(unsigned)(next-p))break;' in tail
assert '(code==0x20&&len==sizeof(POLY_F3))||(code==0x24&&len==sizeof(POLY_FT3))' in tail
assert re.findall(r'p\[(\d+)\]=',tail)==['4','5','6'] and 'p+=len;' in tail
# All prior render, geometry & gameplay functions remain exactly the same.
for file,start,end,replace in [
 ('escort_scene.h','escort_npc_draw();\n // Cool reflected','day_health_hud();escort_dialog_draw();','escort_npc_draw();alice_draw();'),
 ('moon_scene.h','// Source C1504--1548','day_health_hud();','alice_draw();'),
 ('fire_scene.h','// Warm/carmine local cast','day_health_hud();','alice_draw();')]:
 x=(a.source_baseline/file).read_text();y=(a.source_current/file).read_text()
 b=y.index(start);e=y.index(end,b)
 assert y[:b]+replace+y[e:]==x,(file,b,e)
print('PASS only three local light wrappers and bounded model-packet RGB postprocessor change; same geometry, gameplay, materials, other draw paths and hit-flash guard')
# The earlier diagnostic builds use the visually identical v2 loop;
# the final guarded v3 only checks 8 bytes before reading the GPU command.
g=a.guard_baseline/'src'
assert {k for k in files(g) if files(g)[k]!=new[k]}=={'alice_model.h'}
u=(g/'alice_model.h').read_text()
assert n==u.replace('for(unsigned char *p=start;p<next;){\n  unsigned len=(p[3]+1u)*4u,code=p[7]&0xfc;\n  if(len<8||len>(unsigned)(next-p))break;','for(unsigned char *p=start;(unsigned)(next-p)>=8u;){\n  unsigned len=(p[3]+1u)*4u;\n  if(len<8||len>(unsigned)(next-p))break;\n  unsigned code=p[7]&0xfc;')
def img(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
paths=sorted(f for f in a.capture_root.glob('*.ppm') if (a.baseline/f.name).is_file() and (a.off/f.name).is_file() and (a.human_off/f.name).is_file())
assert len(paths)>=320
changed=0;pixels=0;n_edge=0
for f in paths:
 x,y,u,v=[img(d/f.name) for d in (a.baseline,a.capture_root,a.off,a.human_off)]
 assert np.array_equal(x,u),f
 assert np.array_equal(y,img(a.guard_baseline/'build'/f.name)),f
 m=np.any(x!=y,axis=2)
 if not m.any():continue
 assert f.name.startswith(('escort-','moon-','fire-')),f
 assert np.array_equal(x[:44,:85],y[:44,:85]),f
 s=np.any(x!=v,axis=2)
 # A few model pixels share exactly the old background colour. Include
 # the one-pixel 4-neighbour boundary of independently rendered support.
 adj=s.copy();adj[1:]|=s[:-1];adj[:-1]|=s[1:];adj[:,1:]|=s[:,:-1];adj[:,:-1]|=s[:,1:]
 assert not np.any(m&~adj),f
 n_edge+=int(np.sum(m&~s));changed+=1;pixels+=int(m.sum())
assert changed==82 and pixels==322334 and n_edge==32
print(f'PASS {len(paths)} matching full-suite CUE native views: disabled-light frames exact to prior, guarded vs v2 exact; {changed} lit model views change, {pixels} pixels restricted to model support plus {n_edge} one-pixel colour-coincident boundary pixels. HUD exact.')
# Source-local red-class median calibration from visually selected private
# C1308/C1332/C1348 hair crops (not an exact pose/source pixel comparison).
targets=[('escort-root',[28,1,0]),('escort-tier2',[32,3,0]),('escort-inner',[30,1,0])]
def median_red(x,m):
 r,g,b=x.transpose(2,0,1);z=m&(r>10)&(r>g*1.5)&(r>b*1.5)
 assert int(z.sum())>100
 return np.median(x[z],axis=0).astype(int)
old_total=new_total=0
for name,source in targets:
 f=f'{name}.ppm';x,y,off=[img(d/f) for d in (a.baseline,a.capture_root,a.human_off)]
 m=np.any(x!=off,axis=2);v,u=np.where(m);m[int(v.min()+.55*(v.max()-v.min())):,:]=False
 q=np.array(source);o=median_red(x,m);n=median_red(y,m)
 od,nd=int(abs(o-q).sum()),int(abs(n-q).sum());assert nd<od
 old_total+=od;new_total+=nd
 print(f'PASS {name} red-class local source median {q.tolist()}, native {o.tolist()} -> {n.tolist()}, distance {od} -> {nd}')
print(f'PASS 3 selected red-class local source comparisons {old_total} -> {new_total}; different pose and lighting, not a global fidelity score')
def lines(d,tag):return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith(tag)]
for fmt in ('exe','cue'):
 assert sum(l.startswith('PASS') for l in (a.capture_root/f'test-{fmt}.log').read_text().splitlines())==240
 for m,tag,num in [('escortpacket','PACKET ',2816),('escortfirstpacket','PACKET ',256),('sandplant','SANDPACKET ',256),('sandrock','SANDROCKPACKET ',256)]:
  b=a.baseline/f'{m}-{fmt}';c=a.capture_root/f'{m}-{fmt}'
  old=lines(b,tag);new=lines(c,tag)
  assert len(old)==len(new)==num
  for x,y in zip(old,new):
   assert x.split(' bytes ')[0]==y.split(' bytes ')[0] and int(y.split(' drop ')[-1].split()[0])==0,(m,x,y)
  assert re.findall(r'600 VBlanks updates (\d+)',(b/'trace.log').read_text())==re.findall(r'600 VBlanks updates (\d+)',(c/'trace.log').read_text())
  print(f'PASS {fmt} {m}: {num} matched logic/stress records, zero rejected GPU submissions, benchmark update counts retained')
 for m in ['sandrocklate','sandload']:
  b=a.baseline/f'{m}-{fmt}';c=a.capture_root/f'{m}-{fmt}'
  assert re.findall(r'600 VBlanks updates (\d+)',(b/'trace.log').read_text())==re.findall(r'600 VBlanks updates (\d+)',(c/'trace.log').read_text())
  assert {x.name for x in b.glob('*.ppm')}=={x.name for x in c.glob('*.ppm')}
  for x in b.glob('*.ppm'):assert x.read_bytes()==(c/x.name).read_bytes(),x
  print(f'PASS {fmt}: {m} unlit native captures and benchmark exact')
# Any supplemental current native images shared between main baselines
# are unchanged unless from the three intended human lighting scenes.
extra=[f for f in a.capture_root.glob('*.ppm') if (a.baseline/f.name).exists() and f.read_bytes()!=(a.baseline/f.name).read_bytes() and not f.name.startswith(('escort-','moon-','fire-'))]
assert not extra,extra

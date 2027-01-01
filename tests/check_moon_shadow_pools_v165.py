"""Local PS1 corridor light-pool and fixed-update native proof, C1504–1540."""
from pathlib import Path
import argparse,hashlib,re,subprocess,tempfile,shutil
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for n in ('baseline','candidate','neutral'):p.add_argument(n,type=Path)
a=p.parse_args()
def sources(r):return {f.name:hashlib.sha256(f.read_bytes()).digest()for f in(r/'src').iterdir()if f.is_file()}
old,new,off=map(sources,(a.baseline,a.candidate,a.neutral))
assert old.keys()==new.keys()==off.keys()
assert {n for n in old if old[n]!=new[n]}=={'moon_scene.h','moon_light_field.h'}
assert {n for n in old if old[n]!=off[n]}=={'moon_scene.h'}
b=(a.baseline/'src/moon_scene.h').read_text();c=(a.candidate/'src/moon_scene.h').read_text();z=(a.neutral/'src/moon_scene.h').read_text()
oldformula='int ar=clamp(35+((al>>16)&255)*95/255,0,130),ag=clamp(38+((al>>8)&255)*95/255,0,133),ab=clamp(40+(al&255)*105/255,0,145);'
newformula='int ar=clamp(68+((al>>16)&255)*62/255,0,130),ag=clamp(60+((al>>8)&255)*73/255,0,133),ab=clamp(72+(al&255)*73/255,0,145);'
assert b.count(oldformula)==1 and b.replace(oldformula,newformula)==c
i=b.index('static unsigned moon_light_node_kind(');j=b.index('static unsigned moon_light_node(',i)
e=b[:i]+'''static unsigned moon_light_node_kind(int x,int z,int wall){(void)x;(void)z;(void)wall;return 0x808080;}\n'''+b[j:]
i=e.index(' unsigned al=moon_lighting(player.x,player.z);');j=e.index('day_health_hud();',i)
assert z==e[:i]+' alice_draw_lit(0x808080);'+e[j:]
assert (a.baseline/'tests/psx_harness.c').read_bytes()==(a.candidate/'tests/psx_harness.c').read_bytes()
with tempfile.TemporaryDirectory() as t:
 d=Path(t);(d/'src').mkdir();shutil.copy(a.candidate/'tools/make_moon_light_field.py',d/'make_moon_light_field.py')
 subprocess.run(['python',str(d/'make_moon_light_field.py')],cwd=d,check=True)
 assert (d/'src/moon_light_field.h').read_bytes()==(a.candidate/'src/moon_light_field.h').read_bytes()
# Verify the grid layout and that the source-guided change stays in the
# intended floor/wall regions rather than changing the full moon map.
def field(r,name):
 s=(r/'src/moon_light_field.h').read_text();m=re.search(name+r'\[MOON_LNX\*MOON_LNZ\]=\{(.*?)\};',s,re.S);return np.array([int(x,16)for x in re.findall(r'0x[0-9a-f]{6}',m.group(1))]).reshape(41,44)
for name in ('moon_local_light','moon_local_wall_light'):
 u,v=[field(r,name)for r in(a.baseline,a.candidate)]
 changed=np.argwhere(u!=v);assert len(changed)>0
 for j,i in changed:
  x,z0=-1600+80*i,-480+80*j
  assert x<300 and (z0<1050 or -1590<x<-1000), (name,x,z0)
 print(name,len(changed),'changed nodes of 1804')
print('PASS only the two independently generated local light fields and actor-light formula change; geometry, relief/materials, collisions, gameplay and harness exact')
def img(f):return np.array(Image.open(f).convert('RGB')).astype(int)
def lines(d,tag):return [l for l in(d/'trace.log').read_text().splitlines()if l.startswith(tag)]
def norm(s,rx):return re.sub(rx,'',s)
def exact(x,y,count):
 n={f.name for f in x.glob('*.ppm')};assert len(n)==count and n=={f.name for f in y.glob('*.ppm')};assert all((x/f).read_bytes()==(y/f).read_bytes()for f in n)
# Opaque HUD native atlas, measured at projected texel centres.
h=(a.candidate/'src/day_health_texture.h').read_text();body=re.search(r'uint16_t\s+day_health_tex_rle\[\d+\].*?\{(.*?)\};',h,re.S).group(1)
w=[int(v,16)for v in re.findall(r'0x[0-9a-f]{4}',body)];i=0;out=[]
while i<len(w):
 code=w[i];i+=1;k=code&0x7fff
 if code&0x8000:out.extend([w[i]]*k);i+=1
 else:out.extend(w[i:i+k]);i+=k
hud=np.array(out,dtype=np.uint16).reshape(192,64)
uu=np.round(np.arange(64)*63/64).astype(int);vv=np.round(np.arange(32)*31/32).astype(int)
for fmt in('exe','cue'):
 full=[[l for l in(r/'build'/f'test-{fmt}.log').read_text().splitlines()if l.startswith(('PASS','bird '))]for r in(a.baseline,a.candidate)]
 assert len(full[0])==len(full[1])==246 and full[0]==full[1]
 d=[r/'build'/f'moonrelief-{fmt}'for r in(a.baseline,a.candidate,a.neutral)]
 records=[lines(q,'MOONCORRIDOR ')for q in d];assert all(len(q)==73 for q in records)
 assert all([norm(s,r' polys \d+')for s in q]==[norm(s,r' polys \d+')for s in records[0]]for q in records)
 orbit=[lines(q,'MOONPACKET ')for q in d[:2]];assert len(orbit[0])==len(orbit[1])==1024
 assert [norm(s,r' bytes \d+')for s in orbit[0]]==[norm(s,r' bytes \d+')for s in orbit[1]]
 assert all(s.endswith(' drop 0')for q in orbit for s in q)
 bench=[lines(q,'MOONBENCH ')for q in d[:2]];assert len(bench[0])==len(bench[1])==4 and bench[0]==bench[1]
 names={f.name for f in d[0].glob('*.ppm')};assert len(names)==73 and all({f.name for f in q.glob('*.ppm')}==names for q in d)
 hp={l.split()[1]:int(re.search(r' hp (\d+)',l)[1])for l in records[0]}
 changed=total=0
 for name in sorted(names):
  u,v,w=[img(q/name)for q in d];diff=np.any(u!=v,2);m=np.any(u!=w,2)|np.any(v!=w,2)
  assert not np.any(diff&~m),name
  mask=hud[hp[name.removeprefix('mooncorridor-').removesuffix('.ppm')]*32+vv[:,None],uu[None,:]]!=0
  assert np.array_equal(u[11:43,18:82][mask],v[11:43,18:82][mask]),name
  changed+=int(diff.any());total+=int(diff.sum())
 assert changed>=60 and total>0
 if fmt=='cue':
  for r in(a.baseline,a.candidate,a.neutral):exact(r/'build/moonrelief-exe',r/'build/moonrelief-cue',73)
 load=[r/'build'/f'moonload-{fmt}'for r in(a.baseline,a.candidate)]
 for tag in ('MOONLOAD ','MOONPHASE '):assert lines(load[0],tag)==lines(load[1],tag)
 names={f.name for f in load[0].glob('*.ppm')};assert len(names)==9 and names=={f.name for f in load[1].glob('*.ppm')}
 for name in names:
  if name!='moonload-corridor.ppm':assert (load[0]/name).read_bytes()==(load[1]/name).read_bytes()
 print(f'PASS {fmt}: 73 matched native views, {changed} changed / {total} pixels within fixed-update neutral lighting support; opaque HUD exact; 1024 orbit states, four benchmarks, load/reload tags, eight non-corridor load snapshots, 240 controls and bird traces exact')
# Local source RGB quartiles measured from manually selected 4:3 image
# crops (C1504/1512/1540/1524). Camera and character pose differ; these
# are direction-of-change checks, not a reconstruction fidelity score.
targets=[
 ('entry',(70,178,132,238),[[8,14,0],[21,20,0],[42,28,1],[53,35,2]],725,220),
 ('entry',(12,25,70,95),[[43,29,0],[77,56,2],[130,94,5],[170,129,14]],162,162),
 ('entry',(248,25,309,95),[[40,42,0],[73,63,3],[124,102,9],[165,138,17]],211,211),
 ('bend',(63,183,120,239),[[13,27,1],[58,62,13],[89,88,26],[103,103,35]],298,171),
 ('side',(60,175,125,235),[[0,0,0],[1,1,0],[1,1,0],[5,3,1]],519,333),
 ('side',(246,38,309,95),[[0,3,0],[0,9,3],[2,24,12],[5,40,23]],355,283),
 ('gold',(65,185,124,235),[[0,0,0],[1,1,0],[2,1,0],[5,3,1]],454,122),
 ('relief',(245,45,300,100),[[0,4,1],[1,11,4],[2,24,12],[6,40,23]],151,149),
 ('room',(110,18,210,65),[[68,79,4],[116,121,11],[195,188,28],[243,238,44]],212,212)]
for name,box,q,o,n in targets:
 x0,y0,x1,y1=box
 vals=[]
 for r in(a.baseline,a.candidate):
  v=np.quantile(img(r/'build/moonrelief-cue'/f'mooncorridor-{name}.ppm')[y0:y1,x0:x1].reshape(-1,3),[.25,.5,.75,.9],axis=0).astype(int)
  vals.append(int(abs(v-np.array(q)).sum()))
 assert vals==[o,n] and n<=o
 print('PASS local source quartile distance',name,box,o,'to',n)
x,y=a.baseline/'build',a.candidate/'build'
names={f.name for f in x.glob('*.ppm')};assert len(names)==320 and names=={f.name for f in y.glob('*.ppm')}
changed=total=0
for name in sorted(names):
 u,v=img(x/name),img(y/name);diff=np.any(u!=v,2)
 if diff.any():
  assert name.startswith('moon-'),name
  changed+=1;total+=int(diff.sum())
exact(a.candidate/'build/full-exe',a.candidate/'build/full-cue',320)
for name in ('moon-orb-hit.ppm','moon-final-zero.ppm'):
 u,v=img(x/name),img(y/name)
 mask=(u[:,:,0]>180)&(u[:,:,1]<70)&(u[:,:,2]<60);mask[:45]=False;mask[:,0:100]=False;mask[:,215:]=False
 assert mask.sum()>30 and np.array_equal(u[mask],v[mask]),name
print(f'PASS 320 full controller-suite images: {changed} local lunar lighting changes, {total} pixels, {320-changed} byte-identical; EXE/CUE exact; sampled damage-flash red pixels exact')

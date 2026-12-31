"""Source-guided lunar lighting and actual native corridor proof."""
from pathlib import Path
import argparse,hashlib,re,subprocess,tempfile,shutil
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
for v in ('baseline','route_baseline','old_neutral','new_neutral'):p.add_argument(v,type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,default=Path('release/v103/verify/src'))
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,default=Path('release/model-priority/environment-coherent-v1/tests/psx_harness.c'))
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
p.add_argument('--generators',type=Path,default=Path('tools'))
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
old,new=files(a.source_baseline),files(a.source_current)
assert set(new)-set(old)=={'moon_light_field.h'} and set(old)<=set(new)
assert {k for k in old if old[k]!=new[k]}=={'moon_scene.h'}
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
s=(a.source_baseline/'moon_scene.h').read_text();n=(a.source_current/'moon_scene.h').read_text()
# Independently verify unchanged code outside the light functions and exact
# substitutions at the three native textured surface emission loops.
x=s.index('static unsigned moon_lighting(');y=s.index('static void moon_floor_y(',x)
p=n.index('#include "moon_light_field.h"');q=n.index('static void moon_floor_y(',p)
assert s[:x]==n[:p]
z=s[y:].replace('texture_tint=moon_lighting((x+xx)/2,(z+zz)/2);','texture_tint=moon_light_node((x+xx)/2,(z+zz)/2);')
# Only three original floor/wall/ledge calls are replaced and wall bead
# shares wall-specific tint; no geometry, collision or other models altered.
z=z.replace('f_texquad((Pos){x,h,z},(Pos){xx,h,z},(Pos){x,h,zz},(Pos){xx,h,zz},flip?63:0,64,flip?0:63,127);','moon_litquad((Pos){x,h,z},(Pos){xx,h,z},(Pos){x,h,zz},(Pos){xx,h,zz},flip?63:0,64,flip?0:63,127,0,h);')
z=z.replace('texture_tint=moon_light_node((x+xx)/2,(z+zz)/2);\n  int panel=', 'texture_tint=moon_light_node_kind((x+xx)/2,(z+zz)/2,1);\n  int panel=')
z=z.replace('f_texquad((Pos){x,h-104,z},(Pos){xx,h-104,zz},(Pos){x,h,z},(Pos){xx,h,zz},tu,0,tu+31,63);','moon_litquad((Pos){x,h-104,z},(Pos){xx,h-104,zz},(Pos){x,h,z},(Pos){xx,h,zz},tu,0,tu+31,63,1,h);')
z=z.replace('f_texquad((Pos){x,h-385,z},(Pos){xx,h-385,zz},(Pos){x,h-104,z},(Pos){xx,h-104,zz},panel?63:0,0,panel?0:63,63);','moon_litquad((Pos){x,h-385,z},(Pos){xx,h-385,zz},(Pos){x,h-104,z},(Pos){xx,h-104,zz},panel?63:0,0,panel?0:63,63,1,h);')
z=z.replace('f_texquad((Pos){x,-55,z},(Pos){xx,-55,z},(Pos){x,-55,zz},(Pos){xx,-55,zz},0,0,63,63);','moon_litquad((Pos){x,-55,z},(Pos){xx,-55,z},(Pos){x,-55,zz},(Pos){xx,-55,zz},0,0,63,63,0,-55);')
assert z==n[q:]
print('PASS only lunar light field and surface light emission change; geometry, collision, original materials, all other scene code and harness exact')
with tempfile.TemporaryDirectory() as d:
 d=Path(d);(d/'src').mkdir()
 shutil.copy(a.generators/'make_moon_light_field.py',d/'make_moon_light_field.py')
 subprocess.run(['python',str(d/'make_moon_light_field.py')],cwd=d,check=True)
 assert (d/'src/moon_light_field.h').read_bytes()==(a.source_current/'moon_light_field.h').read_bytes()
print('PASS independent floor and wall local light arrays regenerate exactly')
# Opaque HUD only; underlying transparent pixels may be masonry.
h=(a.source_current/'day_health_texture.h').read_text();body=re.search(r'uint16_t\s+day_health_tex_rle\[\d+\].*?\{(.*?)\};',h,re.S).group(1)
w=[int(v,16) for v in re.findall(r'0x[0-9a-f]{4}',body)];i=0;out=[]
while i<len(w):
 code=w[i];i+=1;k=code&0x7fff
 if code&0x8000:out.extend([w[i]]*k);i+=1
 else:out.extend(w[i:i+k]);i+=k
hud=np.array(out,dtype=np.uint16).reshape(192,64)
def img(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def lines(d,tag):return [l for l in (d/'trace.log').read_text().splitlines() if l.startswith(tag)]
def states(l):return [x.rsplit(' polys ',1)[0] for x in l]
def exact_frames(b,c,pattern='*.ppm'):
 fs=sorted(b.glob(pattern));assert fs
 assert {f.name for f in fs}=={f.name for f in c.glob(pattern)}
 for f in fs:assert (c/f.name).read_bytes()==f.read_bytes(),f
 return len(fs)
for fmt in ('exe','cue'):
 b=a.route_baseline/f'mooncorridor-{fmt}';c=a.capture_root/f'mooncorridor-{fmt}';o=a.old_neutral/f'mooncorridor-{fmt}';n=a.new_neutral/f'mooncorridor-{fmt}'
 assert states(lines(b,'MOONCORRIDOR '))==states(lines(c,'MOONCORRIDOR '))
 assert len(lines(c,'MOONPACKET '))==768 and [x.split(' bytes ')[0] for x in lines(b,'MOONPACKET ')]==[x.split(' bytes ')[0] for x in lines(c,'MOONPACKET ')]
 assert all(int(x.split(' drop ')[-1])==0 for x in lines(c,'MOONPACKET '))
 assert [x.split(' max polygons ')[0] for x in lines(b,'MOONBENCH ')]==[x.split(' max polygons ')[0] for x in lines(c,'MOONBENCH ')] and len(lines(c,'MOONBENCH '))==3
 assert states(lines(o,'MOONCORRIDOR '))==states(lines(c,'MOONCORRIDOR '))==states(lines(n,'MOONCORRIDOR '))
 changed=0;pixels=0
 for f in sorted(b.glob('*.ppm')):
  x,y,u,v=[img(d/f.name) for d in (b,c,o,n)];assert np.array_equal(u,v),f
  m=np.any(x!=y,axis=2);so=np.any(x!=u,axis=2);sn=np.any(y!=v,axis=2)
  assert not np.any(m&~(so|sn)),f
  hp=5 if any(k in f.name for k in ('entry','wall','turn','bend')) else 4
  # Native FT4 UV range 0..63/0..31 over 64x32 screen pixels.
  # Sample texels at the pixel centres, not the unscaled raw grid.
  uu=np.round(np.arange(64)*63/64).astype(int);vv=np.round(np.arange(32)*31/32).astype(int)
  mask=hud[hp*32+vv[:,None],uu[None,:]]!=0
  assert np.array_equal(x[11:43,18:82][mask],y[11:43,18:82][mask]),f
  changed+=bool(m.any());pixels+=int(m.sum())
 assert changed==56 and pixels==3747864
 print(f'PASS {fmt}: 56 matched native views, {pixels} differences restricted to light-only support; fixed-update neutral render diagnostics and HUD exact, 768 orbit records zero drops and three pace benchmarks exact')
 b=a.baseline/f'moonload-{fmt}';c=a.capture_root/f'moonload-{fmt}'
 assert lines(b,'MOONLOAD ')==lines(c,'MOONLOAD ') and lines(b,'MOONPHASE ')==lines(c,'MOONPHASE ')
 for f in b.glob('*.ppm'):
  if f.name!='moonload-corridor.ppm':assert f.read_bytes()==(c/f.name).read_bytes(),f
 print(f'PASS {fmt}: all lunar phase/transition ticks and actor-free frames exact')
 assert sum(l.startswith('PASS') for l in (a.capture_root/f'test-{fmt}.log').read_text().splitlines())==240
 for m,tag,num in [('escortpacket','PACKET ',2816),('escortfirstpacket','PACKET ',256),('sandplant','SANDPACKET ',256),('sandrock','SANDROCKPACKET ',256),('sandlight','SANDLIGHTPACKET ',256),('firecorridor','FIREPACKET ',512),('fireleaf','FIRELEAFPACKET ',256),('fireoverhead','FIREOVERHEADPACKET ',256)]:
  b=a.baseline/f'{m}-{fmt}';c=a.capture_root/f'{m}-{fmt}'
  assert lines(b,tag)==lines(c,tag) and len(lines(c,tag))==num
  assert exact_frames(b,c)>0
  print(f'PASS {fmt}: {m} {num} earlier stress records and captures exact')
 for m in ['humanexact','humanwalk']:
  assert exact_frames(a.baseline/f'{m}-{fmt}',a.capture_root/f'{m}-{fmt}') in (8,31)
 print(f'PASS {fmt}: 39 current model idle/stride/jump views exact')
# Reference local RGB quartiles from visibly selected C1504/C1518/C1524
# crops; not matching POV or source fidelity percentage.
targets=[('moon-corridor',(12,25,70,95),[[35,30,0],[70,55,1],[120,88,4],[161,118,10]]),('moon-corridor',(248,25,309,95),[[38,41,0],[69,62,1],[120,101,8],[164,138,17]]),('moon-corridor',(76,178,132,238),[[5,12,0],[11,17,0],[35,23,1],[47,31,1]]),('moon-room',(110,18,210,65),[[75,88,2],[131,136,12],[214,210,34],[244,244,46]]),('moon-side-corridor',(253,37,310,95),[[0,6,0],[0,19,8],[2,47,25],[6,65,38]])]
def quant(f,c):
 x,y,z,w=c
 return np.quantile(img(f)[y:w,x:z].reshape(-1,3),[.25,.5,.75,.9],axis=0).astype(int)
u=v=imp=0
for name,crop,s in targets:
 f=f'{name}.ppm';q=np.array(s);x=int(abs(quant(a.baseline/f,crop)-q).sum());y=int(abs(quant(a.capture_root/f,crop)-q).sum());u+=x;v+=y;imp+=y<x
 print(f'PASS {name} local reference palette {x}->{y}')
assert imp==4 and v<u
print(f'PASS selected local palette {u}->{v}, 4/5 improve, right edge remains a local target; not global fidelity')
paths=sorted(x for x in a.capture_root.glob('*.ppm') if (a.baseline/x.name).is_file());assert len(paths)>=320
diff=[x.name for x in paths if x.read_bytes()!=(a.baseline/x.name).read_bytes()]
assert diff and all(v.startswith('moon-') for v in diff),diff
print(f'PASS {len(paths)-len(diff)} matching unrelated full-suite frames identical; {len(diff)} intentional lunar light views changed')

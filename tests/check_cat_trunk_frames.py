"""Dark bark palette, root silhouette, collision and preserved actor tests."""
from pathlib import Path
import argparse,re,json,hashlib,subprocess,tempfile
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path)
p.add_argument('diagnostic',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--atlas',type=Path,default=None)
p.add_argument('--bark-header',type=Path,default=None)
p.add_argument('--scene-source',type=Path,default=None)
a=p.parse_args()
root=Path(__file__).resolve().parents[1]
ref=json.loads((root/'tests/cat_trunk_reference.json').read_text())
def frame(root,mode,fmt,name):return np.asarray(Image.open(root/f'{mode}-{fmt}'/f'{mode}-{name}.ppm')).astype(np.int32)
def delta(x,y):return np.any(x!=y,2)
def markers(f):
 r,g,b=f.transpose(2,0,1)
 return ((r>105)&(r>g+35)&(g<110)&(r>b+25))|((r>105)&(g>90)&(b>100)&(r<b+70)&(r>g-40))|((g>105)&(g>r+15)&(g>b+15)&(r>15)&(b>15))|((r>160)&(g>100)&(g>b+55)&(b<96))
def trace(root,mode,fmt):
 s=(root/f'{mode}-{fmt}'/'trace.log').read_text()
 if mode=='catground':
  pat=r'^CATGROUND (\w+) frame (\d+) yaw (\d+) root (-?\d+) (-?\d+) (-?\d+) heading (\d+) polys (\d+) mask ([0-9a-f]+)$'
 else:
  pat=r'^CATTRUNK (\d+) frame (\d+) yaw (\d+) root (-?\d+) (-?\d+) (-?\d+) heading (\d+) cols (\d+) polys (\d+) mask ([0-9a-f]+)$'
 return [m.groups() for m in re.finditer(pat,s,re.M)]
for fmt in ('exe','cue'):
 for mode,num in [('catground',4),('cattrunk',8)]:
  o,n,d=(trace(r,mode,fmt) for r in (a.baseline,a.capture_root,a.diagnostic))
  assert len(o)==len(n)==len(d)==num
  assert all(x[:-2]+x[-1:]==y[:-2]+y[-1:]==z[:-2]+z[-1:] for x,y,z in zip(o,n,d))
  if mode=='cattrunk':
   assert all(x[3:8]==('-561','0','850','3072','49') and x[-1]=='1' for x in n)
  print(f'PASS {fmt} {mode}: {num} matched roots/heading/yaw/frames/gems' + ('; 49 collisions at x-561 z850' if mode=='cattrunk' else ''))
total=0
for name in ('reference','normal','approach','orbit'):
 old,new,diag=(frame(r,'catground','exe',name) for r in (a.baseline,a.capture_root,a.diagnostic))
 for r,f in ((a.baseline,old),(a.capture_root,new),(a.diagnostic,diag)):assert np.array_equal(f,frame(r,'catground','cue',name))
 m=markers(old);assert not delta(old,new)[m].any()
 assert not delta(old,diag)[m].any()
 total+=int(m.sum())
 print(f'PASS {name}: old/new tree-related visible differences vs no-trunk render {delta(old,diag).sum()} / {delta(new,diag).sum()}, {m.sum()} actor/HUD/gem markers exact')
for n in range(8):
 old,new,diag=(frame(r,'cattrunk','exe',n) for r in (a.baseline,a.capture_root,a.diagnostic))
 for r,f in ((a.baseline,old),(a.capture_root,new),(a.diagnostic,diag)):assert np.array_equal(f,frame(r,'cattrunk','cue',n))
 # Close tree views deliberately differ by which model pixels are occluded.
 # The no-trunk diagnostic retains the exact underlying pose.
 m=markers(diag);om=delta(old,diag);nm=delta(new,diag);common=m&~om&~nm
 assert common.sum()>500 and not delta(old,new)[common].any()
 print(f'PASS contact orbit {n}: changed tree-region pixels {delta(old,new).sum()}, common visible markers {common.sum()}, old/new occluded markers {om[m].sum()}/{nm[m].sum()}')
 if n==2:
  mid=[int(np.median(np.sum(k[150:175,90:230],axis=1))) for k in (om,nm)]
  base=[int(np.median(np.sum(k[195:215,90:230],axis=1))) for k in (om,nm)]
  assert mid==[97,86] and base==[21,48],(mid,base)
  print(f'PASS local projected root flare: lower median width {base[0]}->{base[1]}, mid {mid[0]}->{mid[1]} pixels')
err_old=err_new=0
for z in ref['zones']:
 l,t,r,b=z['native_box'];values=[];blues=[]
 for rr in (a.baseline,a.capture_root):
  f=frame(rr,z['native_mode'],'exe',z['native_frame'])[t:b,l:r]
  r1,g,b1=f.transpose(2,0,1);m=(r1<100)&(g<100)&(b1<100)
  assert m.sum()>100;values.append(f[m].mean(0));blues.append(int(((b1>r1+2)&(b1>g+2)&m).sum()))
 tar=np.array(z['mean_rgb']);eo,en=(float(np.linalg.norm(x-tar)) for x in values)
 assert en<eo,(z['name'],eo,en);err_old+=eo;err_new+=en
 print(f'PASS {z["name"]}: source {tar.round(2)}, native {values[0].round(2)} -> {values[1].round(2)}; RGB mean distance {eo:.2f} -> {en:.2f}')
 if z['name']=='close-blue':assert blues[0]==0 and blues[1]>3000;print(f'PASS visible cool-ridge marker pixels {blues[0]}->{blues[1]}')
assert err_new<err_old*.6
print(f'PASS five local bark mean-color distances summed {err_old:.2f}->{err_new:.2f}; approximate source correspondence')
# The previously calibrated ground samples must remain byte-identical.
o=frame(a.baseline,'catground','exe','reference');n=frame(a.capture_root,'catground','exe','reference')
zones=json.loads((root/'tests/cat_clearing_reference.json').read_text())['zones']
for z in zones:
 l,t,r,b=z['native_box'];assert np.array_equal(o[t:b,l:r],n[t:b,l:r]),z['name']
print('PASS all six v0.62 ground sample regions exact')
# Same 52 live camera poses, model and HUD unaffected in initial clearing.
names=[f'{z}-orbit-{i}' for z in range(2) for i in range(8)]+[f'{z}-act{act}-{i}' for z in range(2) for act in range(3) for i in range(6)]
for name in names:
 old=frame(a.baseline,'catframe','exe',name);new=frame(a.capture_root,'catframe','exe',name)
 assert np.array_equal(old,frame(a.baseline,'catframe','cue',name))
 assert np.array_equal(new,frame(a.capture_root,'catframe','cue',name))
 m=markers(old);assert not delta(old,new)[m].any(),name;total+=int(m.sum())
print(f'PASS 52 initial camera poses + four local views: {total} colored actor/HUD/gem marker pixels exact')
for fmt in ('exe','cue'):
 assert np.array_equal(frame(a.capture_root,'catreplay',fmt,'before'),frame(a.capture_root,'catreplay',fmt,'after'))
 for state in ('before','after'):assert np.array_equal(frame(a.baseline,'forestreplay',fmt,state),frame(a.capture_root,'forestreplay',fmt,state))
 print(f'PASS {fmt}: cat re-entry exact at matched phase; shared A forest material unchanged')
assert hashlib.sha256((a.atlas or root/'src/cat_textures.h').read_bytes()).hexdigest()==ref['v062_cat_atlas_file_sha256']
scene=(a.scene_source or root/'src/cat_scene.h').read_text()
m=re.search(r'static const Trunk cat_trunks\[\]=\{(.*?)\};',scene,re.S);assert m
trunks=[list(map(int,re.findall(r'-?\d+',v))) for v in re.findall(r'\{([^}]+)\}',m.group(1))]
assert trunks==ref['v062_collision_trunks'] and len(trunks)==15
c=re.search(r'static int cat_solid\(int x,int z\)\{.*?\n\}',scene,re.S).group(0)
assert hashlib.sha256(c.encode()).hexdigest()==ref['v062_cat_solid_sha256']
print('PASS all 15 existing collision centers/radii/heights and cat_solid function exact')

# Native C decoder using checked-in (or archived) bark header, exact RLE.
with tempfile.TemporaryDirectory() as td:
 path=Path(td);(path/'cat_bark_texture.h').write_bytes((a.bark_header or root/'src/cat_bark_texture.h').read_bytes())
 (path/'test.c').write_text("""#include <assert.h>
#include <stdio.h>
#include "texture_rle.h"
#include "cat_bark_texture.h"
int main(void){
 static uint16_t p[4098];p[0]=0x1234;p[4097]=0x5678;
 assert(texture_unpack(p+1,4096,(PackedTexture)PACKED_TEXTURE(cat_bark_tex_rle)));
 assert(p[0]==0x1234&&p[4097]==0x5678);
 for(int i=1;i<=4096;i++){putchar(p[i]&255);putchar(p[i]>>8);}
 return 0;
}""")
 subprocess.run(['cc','-std=c99','-Wall','-O2','-I'+str(root/'src'),str(path/'test.c'),'-o',str(path/'test')],check=True)
 data=subprocess.check_output([str(path/'test')]);assert hashlib.sha256(data).hexdigest()==ref['bark_rgb555_sha256']
 print('PASS 4096 native bark RGB555 words decoded exactly; previous cat atlas byte-identical')
# Keep the already verified route update-rate budgets.
for fmt in ('exe','cue'):
 def rates(root):
  text=(root/f'test-{fmt}.log').read_text();ret={}
  for area in ('cat','witch','pond','daylight'):
   m=re.search(r'PASS C '+area+r' 600 VBlanks(?:,)? (?:updates )?(\d+)(?: ticks)? max (?:([0-9]+) polys|polygons ([0-9]+)) overflow (\d+)',text)
   assert m and int(m[4])==0,(fmt,area);ret[area]=int(m[1])
  return ret
 assert rates(a.baseline)==rates(a.capture_root)=={'cat':600,'witch':300,'pond':300,'daylight':150}
 print(f'PASS {fmt}: v0.62 route update-rate benchmarks unchanged, zero overflow')

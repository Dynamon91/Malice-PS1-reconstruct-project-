"""First-clearing palette, actor preservation, and native scene-entry checks.
Source reference is represented by six measured local RGB values only."""
from pathlib import Path
import argparse, re, json, hashlib, struct
from PIL import Image
import numpy as np
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--atlas',type=Path,default=None)
a=p.parse_args()
root=Path(__file__).resolve().parents[1]
ref=json.loads((root/'tests/cat_clearing_reference.json').read_text())
def frame(root,mode,fmt,name):return np.asarray(Image.open(root/f'{mode}-{fmt}'/f'{mode}-{name}.ppm')).astype(np.int32)
def trace(root,fmt):
 s=(root/f'catground-{fmt}'/'trace.log').read_text()
 return [m.groups() for m in re.finditer(r'^CATGROUND (\w+) frame (\d+) yaw (\d+) root (-?\d+) (-?\d+) (-?\d+) heading (\d+) polys (\d+) mask ([0-9a-f]+)$',s,re.M)]
def model_markers(f):
 r,g,b=f.transpose(2,0,1)
 red=(r>105)&(r>g+35)&(g<110)&(r>b+25)
 pale=(r>105)&(g>90)&(b>100)&(r<b+70)&(r>g-40)
 iris=(g>105)&(g>r+15)&(g>b+15)&(r>15)&(b>15)
 gem=(r>160)&(g>100)&(g>b+55)&(b<96)
 return red|pale|iris|gem
def diff(x,y):return np.any(x!=y,2)
for fmt in ('exe','cue'):
 o,n=trace(a.baseline,fmt),trace(a.capture_root,fmt)
 assert len(o)==len(n)==4
 assert all(x[:-2]+x[-1:]==y[:-2]+y[-1:] for x,y in zip(o,n))
 assert all(abs(int(x[-2])-int(y[-2]))<=20 for x,y in zip(o,n))
 print(f'PASS {fmt}: four matched controller poses, roots, headings, yaw, simulation frames and gems; <=20 packet variation')
total=0
for name in ('reference','normal','approach','orbit'):
 old=frame(a.baseline,'catground','exe',name);new=frame(a.capture_root,'catground','exe',name)
 assert np.array_equal(old,frame(a.baseline,'catground','cue',name))
 assert np.array_equal(new,frame(a.capture_root,'catground','cue',name))
 m=model_markers(old)
 assert not diff(old,new)[m].any(),(name,int(diff(old,new)[m].sum()))
 total+=int(m.sum())
 print(f'PASS {name}: {diff(old,new).sum()} changed background pixels; {m.sum()} actor/HUD/gem marker pixels exact; EXE=CUE')
old=frame(a.baseline,'catground','exe','reference');new=frame(a.capture_root,'catground','exe','reference')
assert np.array_equal(old[:45],new[:45])
print('PASS R2 comparison: upper 14400 pixels exact')
err_old=err_new=0
for z in ref['zones']:
 l,t,r,b=z['native_box'];values=[]
 for f in (old,new):
  crop=f[t:b,l:r]; rr,g,bb=crop.transpose(2,0,1)
  if z['name']=='stone':m=(rr>g+4)&(g>bb+6)&(rr<160)
  else:m=(g>rr+4)&(g>bb+3)&(rr<40)
  assert m.sum()>100
  values.append(crop[m].mean(0))
 target=np.array(z['mean_rgb'])
 eo,en=(float(np.linalg.norm(x-target)) for x in values)
 if 'foreground' in z['name']:
  # In the unoccluded dark foreground use ALL texels, not a green-only
  # threshold that drops the teal target pixels when blue approaches green.
  print(f'INFO {z["name"]} green-only subset (not representative of teal shadows): {eo:.2f} -> {en:.2f}')
  target=np.array(z['mean_all_rgb'])
  means=[f[t:b,l:r].mean((0,1)) for f in (old,new)]
  eo,en=(float(np.linalg.norm(x-target)) for x in means)
  assert en<eo,(z['name'],eo,en)
  print(f'PASS {z["name"]} full tile: source {target.round(1)}, native {means[0].round(1)} -> {means[1].round(1)}; RGB mean distance {eo:.2f} -> {en:.2f}')
 else:
  assert en<eo,(z['name'],eo,en)
  print(f'PASS {z["name"]}: source {target.round(1)}, native {values[0].round(1)} -> {values[1].round(1)}; RGB mean distance {eo:.2f} -> {en:.2f}')
  if z['name']=='stone':
   target=np.array(z['mean_all_rgb'])
   raw_old,raw_new=(float(np.linalg.norm(f[t:b,l:r].mean((0,1))-target)) for f in (old,new))
   assert raw_new<raw_old
   print(f'PASS whole stone sample including cracks: {raw_old:.2f} -> {raw_new:.2f}')
 err_old+=eo;err_new+=en
assert err_new<err_old*.4
print(f'PASS six local mean-color distances summed {err_old:.2f}->{err_new:.2f}; not a global game similarity score')
# Repeat the 52 sampled live model poses; background may change, all
# existing colored actor and collectible markers must remain exact.
names=[f'{z}-orbit-{i}' for z in range(2) for i in range(8)]+[f'{z}-act{act}-{i}' for z in range(2) for act in range(3) for i in range(6)]
for name in names:
 old=frame(a.baseline,'catframe','exe',name);new=frame(a.capture_root,'catframe','exe',name)
 assert np.array_equal(old,frame(a.baseline,'catframe','cue',name))
 assert np.array_equal(new,frame(a.capture_root,'catframe','cue',name))
 m=model_markers(old);assert not diff(old,new)[m].any(),(name,int(diff(old,new)[m].sum()))
 total+=int(m.sum())
print(f'PASS 52 matched camera/action views plus four local poses: {total} colored actor/HUD/gem marker pixels preserved')
for fmt in ('exe','cue'):
 before=frame(a.capture_root,'catreplay',fmt,'before');after=frame(a.capture_root,'catreplay',fmt,'after')
 assert np.array_equal(before,after)
 for state in ('before','after'):
  assert np.array_equal(frame(a.baseline,'forestreplay',fmt,state),frame(a.capture_root,'forestreplay',fmt,state))
 print(f'PASS {fmt}: entire cat re-entry frame exact at matching idle phase; A scene unaffected')
# Only first ground atlas replaced; old 23 texture arrays exact.
s=(a.atlas or root/'src/cat_textures.h').read_text();hashes={}
for m in re.finditer(r'(cat_\w+_tex)\[\d+\].*?=\{(.*?)\};',s,re.S):
 words=[int(v,16) for v in re.findall(r'0x[0-9a-f]{4}',m.group(2))]
 hashes[m.group(1)]=hashlib.sha256(struct.pack('<'+'H'*len(words),*words)).hexdigest()
assert hashes['cat_ground_tex']==ref['v062_ground_sha256']
assert sum(hashes[k]!=v for k,v in ref['v061_atlas_sha256'].items())==1
assert all(hashes[k]==v for k,v in ref['v061_atlas_sha256'].items() if k!='cat_ground_tex')
print('PASS first ground atlas only changed; remaining 23 RGB555 arrays exact')
# Keep the measured v0.61 route update-rate budgets (no packet overflow).
for fmt in ('exe','cue'):
 def rates(root):
  text=(root/f'test-{fmt}.log').read_text();ret={}
  for area in ('cat','witch','pond','daylight'):
   m=re.search(r'PASS C '+area+r' 600 VBlanks(?:,)? (?:updates )?(\d+)(?: ticks)? max (?:([0-9]+) polys|polygons ([0-9]+)) overflow (\d+)',text)
   assert m and int(m[4])==0,(fmt,area)
   ret[area]=int(m[1])
  return ret
 assert rates(a.baseline)==rates(a.capture_root)=={'cat':600,'witch':300,'pond':300,'daylight':150}
 print(f'PASS {fmt}: v0.61 route update-rate benchmarks unchanged, zero overflow')

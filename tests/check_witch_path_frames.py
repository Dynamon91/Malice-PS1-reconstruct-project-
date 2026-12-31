"""Path/leaf rendering, source-local colors and actual doorway camera fix."""
from pathlib import Path
import argparse,re,json,hashlib,struct
from PIL import Image
import numpy as np
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path)
p.add_argument('old_diagnostic',type=Path)
p.add_argument('new_diagnostic',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--atlas',type=Path,default=None)
a=p.parse_args()
root=Path(__file__).resolve().parents[1]
ref=json.loads((root/'tests/witch_path_reference.json').read_text())
def frame(root,mode,fmt,name):return np.asarray(Image.open(root/f'{mode}-{fmt}'/f'{mode}-{name}.ppm')).astype(np.int32)
def delta(x,y):return np.any(x!=y,2)
def traces(root,fmt):
 s=(root/f'witchpath-{fmt}'/'trace.log').read_text()
 return [m.groups() for m in re.finditer(r'^WPATH (\S+) frame (\d+) yaw (\d+) root (-?\d+) (-?\d+) (-?\d+) heading (\d+) page (\d+) demo (\d+) mask ([0-9a-f]+) polys (\d+)$',s,re.M)]
def camera(root,fmt):
 s=(root/f'witchpath-{fmt}'/'trace.log').read_text()
 return [m.groups() for m in re.finditer(r'^WITCHCAM (\S+) yaw (\d+) angle (\d+) blocked (\d+) eye (-?\d+) (-?\d+) (-?\d+) root (-?\d+) (-?\d+) (-?\d+)$',s,re.M)]
for fmt in ('exe','cue'):
 o,n=traces(a.baseline,fmt),traces(a.capture_root,fmt)
 assert len(o)==len(n)==7
 assert all(x[0:1]+x[2:-1]==y[0:1]+y[2:-1] for x,y in zip(o,n))
 assert all(x[:-1]==y[:-1] for x,y in zip(o[:3],n[:3]))
 for full,diag in ((o,traces(a.old_diagnostic,fmt)),(n,traces(a.new_diagnostic,fmt))):
  assert len(diag)==2 and all(x[:-1]==y[:-1] for x,y in zip(full[:2],diag))
 print(f'PASS {fmt}: seven path/dialog/door states exact; first three simulation phases and two no-leaf poses exact')
# Separate no-leaf render in each revision isolates visible vegetation
# even though the underlying ground material also changed.
leafmeans={}
for name in ('approach','dialog'):
 data=[]
 for lab,full,diag in [('old',a.baseline,a.old_diagnostic),('new',a.capture_root,a.new_diagnostic)]:
  f=frame(full,'witchpath','exe',name);d=frame(diag,'witchpath','exe',name)
  assert np.array_equal(f,frame(full,'witchpath','cue',name))
  assert np.array_equal(d,frame(diag,'witchpath','cue',name))
  m=delta(f,d);data.append((m.sum(),f[m].mean(0)))
  if name=='approach':leafmeans[lab]=f[m].mean(0)
 assert data[1][0]>data[0][0]
 print(f'PASS {name}: visible leaf-related pixels {data[0][0]} -> {data[1][0]}; EXE=CUE for both full and no-leaf renders')
# Source local color samples: two C slate regions, one J corroboration,
# and C leaf samples (separate cameras/lighting, no exact alignment).
for z in ref['zones']:
 if z['native_frame']:
  l,t,r,b=z['native_box'];values=[]
  for rr in (a.baseline,a.capture_root):
   f=frame(rr,'witchpath','exe',z['native_frame'])[t:b,l:r]
   r1,g,b1=f.transpose(2,0,1);m=(g>r1+5)&(b1>r1+5)&(r1<70);assert m.sum()>100
   values.append(f[m].mean(0))
 else:values=[leafmeans['old'],leafmeans['new']]
 tar=np.array(z['mean_rgb']);eo,en=(float(np.linalg.norm(x-tar)) for x in values)
 assert en<eo,(z['name'],eo,en)
 print(f'PASS {z["name"]}: source {tar.round(2)}, native {values[0].round(2)} -> {values[1].round(2)}; RGB mean distance {eo:.2f} -> {en:.2f}')
# The first matched normal approach and dialogue pages preserve the actor,
# and the dialogue caption and house upper region remain exactly intact.
count=0
for name in ('approach','dialog','items'):
 o,n=(frame(r,'witchpath','exe',name) for r in (a.baseline,a.capture_root))
 r,g,b=o.transpose(2,0,1)
 m=((r>140)&(g<75)&(b<60))|((r>150)&(g>145)&(b>145)&(abs(r-g)<45)&(abs(r-b)<70))
 roi=np.zeros(m.shape,bool)
 if name=='approach':roi[65:220,100:220]=True
 else:roi[100:150,100:220]=True
 m&=roi;assert not delta(o,n)[m].any();count+=int(m.sum())
 if name!='approach':assert np.array_equal(o[:100],n[:100]) and np.array_equal(o[154:210],n[154:210])
print(f'PASS three matched pose actor marker regions ({count} pixels); two upper house/caption regions exact')
# Actual requested orbit is unchanged; old eye enters trunk/house,
# corrected view stays clear at tested door position, including zoom.
def clear(row):
 _,yaw,angle,blocked,ex,ey,ez,px,py,pz=row
 ex,ez,px,pz=map(int,(ex,ez,px,pz));dx,dz=ex-px,ez-pz
 if ez>=6740 and abs(ex)<850:return False
 d=(dx*dx+dz*dz)**.5
 for tx,tz,r in [(-510,6640,315),(710,6770,235)]:
  q=np.clip(((tx-px)*dx+(tz-pz)*dz)/(d*d),90/d,1)
  if (px+dx*q-tx)**2+(pz+dz*q-tz)**2<(r-2)**2:return False
 return True
def model_count(f):
 r,g,b=f.transpose(2,0,1)
 m=((r>140)&(g<75)&(b<60))|((r>150)&(g>145)&(b>145)&(abs(r-g)<45)&(abs(r-b)<70))
 m[:70]=False;m[:,:55]=False;m[:,265:]=False
 return int(m.sum())
for fmt in ('exe','cue'):
 o,n=camera(a.baseline,fmt),camera(a.capture_root,fmt)
 assert len(o)==len(n)==10
 assert all(x[0:2]+x[-3:]==y[0:2]+y[-3:] for x,y in zip(o,n))
 assert all(x[-3:]==('0','0','6680') for x in n)
 assert all(clear(x) for x in n)
 assert sum(not clear(x) for x in o)>=4
 print(f'PASS {fmt}: all ten sampled actual camera rays/eyes clear; requested yaw and doorway root unchanged')
oc,nc=[],[]
for name in [str(i) for i in range(8)]+['zoom']:
 o,n=(frame(r,'witchpath','exe','camera-'+name) for r in (a.baseline,a.capture_root))
 assert np.array_equal(o,frame(a.baseline,'witchpath','cue','camera-'+name))
 assert np.array_equal(n,frame(a.capture_root,'witchpath','cue','camera-'+name))
 oc.append(model_count(o));nc.append(model_count(n))
assert sum(x<300 for x in oc)==4 and min(nc)>2000
print(f'PASS four formerly obstructed views -> zero of nine; colored actor marker range {min(nc)}..{max(nc)}, former side {oc[0]}->{nc[0]}')
# Earlier cat/forest route and all existing models remain unchanged.
for fmt in ('exe','cue'):
 total=0
 for mode in ('catframe','catmodel','catground','cattrunk','catreplay','forestreplay'):
  files=sorted((a.baseline/f'{mode}-{fmt}').glob('*.ppm'));assert files
  for f in files:
   x=np.asarray(Image.open(f));y=np.asarray(Image.open(a.capture_root/f'{mode}-{fmt}'/f.name))
   assert np.array_equal(x,y),(fmt,mode,f.name,int(np.any(x!=y,2).sum()))
  total+=len(files)
 print(f'PASS {fmt}: {total} prior native cat/forest captures pixel-identical')
# Only the two local path/moss arrays changed.
s=(a.atlas or root/'src/cat_textures.h').read_text();hashes={}
for m in re.finditer(r'(cat_\w+_tex)\[\d+\].*?=\{(.*?)\};',s,re.S):
 ws=[int(v,16) for v in re.findall(r'0x[0-9a-f]{4}',m.group(2))]
 hashes[m.group(1)]=hashlib.sha256(struct.pack('<'+'H'*len(ws),*ws)).hexdigest()
assert all(hashes[k]==v for k,v in ref['v064_path_sha256'].items())
assert {k for k,v in hashes.items() if v!=ref['v063_atlas_sha256'][k]}==set(ref['v064_path_sha256'])
print('PASS two path/moss textures changed, remaining 22 arrays exact')
for fmt in ('exe','cue'):
 def rates(root):
  text=(root/f'test-{fmt}.log').read_text();ret={}
  for area in ('cat','witch','pond','daylight'):
   m=re.search(r'PASS C '+area+r' 600 VBlanks(?:,)? (?:updates )?(\d+)(?: ticks)? max (?:([0-9]+) polys|polygons ([0-9]+)) overflow (\d+)',text)
   assert m and int(m[4])==0,(fmt,area);ret[area]=int(m[1])
  return ret
 assert rates(a.baseline)==rates(a.capture_root)=={'cat':600,'witch':300,'pond':300,'daylight':150}
 print(f'PASS {fmt}: v0.63 route update-rate benchmarks unchanged, zero overflow')

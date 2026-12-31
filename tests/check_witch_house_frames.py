"""C350 local color comparisons; native house/witch path pose regressions."""
from pathlib import Path
import numpy as np,re,hashlib,struct,json,argparse
from PIL import Image
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path);p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--atlas-old',type=Path,default=Path('evidence/v064-path-current-source/cat_textures.h'))
p.add_argument('--atlas-new',type=Path,default=Path('src/cat_textures.h'))
p.add_argument('--source-frame',type=Path,default=None)
a=p.parse_args()
root=Path(__file__).resolve().parents[1]
def rgb(p):return np.array(Image.open(p).convert('RGB')).astype(np.int32)
def cut(img,box,kind):
 x,y,X,Y=box;z=img[y:Y,x:X];r,g,b=z.transpose(2,0,1)
 if kind=='masonry':m=(r>55)&(r>g*1.4)&(g>b*1.1)
 elif kind=='lower':m=(r>35)&(r>g*1.25)&(g>b*.9)
 elif kind=='root':m=(g>r*1.3)&(g>b*1.3)&(g>8)&(r<80)
 elif kind=='roof':m=(b>r*1.75)&(b>g*1.3)&(b>15)
 elif kind=='lamp':m=(r>100)&(g>100)&(b<120)&(r>b*1.6)&(g>b*1.6)
 else:raise ValueError(kind)
 return int(m.sum()),z[m].mean(0)
def img(rr,fmt,n):return rgb(rr/f'witchpath-{fmt}'/f'witchpath-{n}.ppm')
def trace(rr,fmt):return (rr/f'witchpath-{fmt}/trace.log').read_text()
def marker(f):
 r,g,b=f.transpose(2,0,1)
 return ((r>140)&(g<75)&(b<60))|((r>150)&(g>145)&(b>145)&(abs(r-g)<45)&(abs(r-b)<70))
def hashes(path):
 s=path.read_text();h={}
 for m in re.finditer(r'(cat_\w+_tex)\[\d+\].*?=\{(.*?)\};',s,re.S):
  ws=[int(v,16) for v in re.findall(r'0x[0-9a-f]{4}',m.group(2))]
  h[m.group(1)]=hashlib.sha256(struct.pack('<'+'H'*len(ws),*ws)).hexdigest()
 return h
def compare():
 r=json.loads((root/'tests/witch_house_reference.json').read_text())
 for z in r['zones']:
  if a.source_frame:
   n,t=cut(rgb(a.source_frame),z['source_box'],z['kind'])
   assert n==z['count'] and np.allclose(t,z['mean_rgb'],atol=1e-8)
  source=np.array(z['mean_rgb'])
  o,n=[cut(img(rr,'exe','dialog'),z['native_box'],z['kind']) for rr in (a.baseline,a.capture_root)]
  assert o[0]>50 and n[0]>50
  eo,en=np.linalg.norm(o[1]-source),np.linalg.norm(n[1]-source)
  assert en<eo,(z['name'],eo,en)
  print(f'PASS {z["name"]}: RGB distance {eo:.2f} -> {en:.2f}, selected pixels {o[0]} -> {n[0]}')
  if z['kind'] in ('root','roof','lamp'):assert n[0]>o[0]
 for fmt in ('exe','cue'):
  o,n=[trace(rr,fmt) for rr in (a.baseline,a.capture_root)]
  def states(s):return [tuple(x.split()[:-1]) for x in s.splitlines() if x.startswith('WPATH ')]
  assert len(states(o))==len(states(n))==7 and states(o)==states(n)
  def cameras(s):return [x for x in s.splitlines() if x.startswith('WITCHCAM ')]
  assert len(cameras(o))==len(cameras(n))==10 and cameras(o)==cameras(n)
  assert 'PASS C witch 600 VBlanks, updates 300 max polygons 1291 overflow 0' in n
  print(f'PASS {fmt}: all seven pose/state/phase samples and ten camera rays exact to v0.64; benchmark 300/600, zero overflow')
  for name in ('dialog','items','circle','square'):
   x,y=[img(rr,fmt,name) for rr in (a.baseline,a.capture_root)]
   assert np.array_equal(x[130:],y[130:])
  x,y=[img(rr,fmt,'approach') for rr in (a.baseline,a.capture_root)]
  assert np.array_equal(x[58:],y[58:])
  print(f'PASS {fmt}: four complete lower dialogue/ground regions and approach below y58 pixel-identical')
  total=0
  for name in [f'camera-{i}' for i in range(8)]+['camera-zoom']:
   x,y=[img(rr,fmt,name) for rr in (a.baseline,a.capture_root)]
   m=marker(x);m[:70]=False;m[:,:55]=False;m[:,265:]=False
   assert int(m.sum())>=2000 and np.array_equal(x[m],y[m])
   total+=int(m.sum())
  print(f'PASS {fmt}: {total} v0.64 actor marker pixels exact across all nine doorway views')
  total=0
  for mode in ('catframe','catmodel','catground','cattrunk','catreplay','forestreplay'):
   for potential in (a.baseline/f'{mode}-{fmt}').glob('*.ppm'):
    assert np.array_equal(rgb(potential),rgb(a.capture_root/f'{mode}-{fmt}'/potential.name)),potential
    total+=1
  assert total==76
  print(f'PASS {fmt}: all 76 earlier native cat/forest captures exact')
 for potential in (a.capture_root/'witchpath-exe').glob('*.ppm'):
  assert np.array_equal(rgb(potential),rgb(a.capture_root/'witchpath-cue'/potential.name))
 print('PASS all 16 current witch-path views EXE/CUE pixel-identical')
 # Later day route has the same animation time when the witch update
 # rate is preserved. Compare the *current* native captures, not prior hashes.
 for fmt in ('exe','cue'):
  old=root/f'evidence/v064-day-live-baseline/horizon-{fmt}'
  new=a.capture_root/f'horizon-{fmt}'
  frames=list(old.glob('*.ppm'));assert len(frames)==26
  assert all(np.array_equal(rgb(p),rgb(new/p.name)) for p in frames)
  print(f'PASS {fmt}: all 26 later daylight horizon/flight captures pixel-identical to v0.64')
 o,n=hashes(a.atlas_old),hashes(a.atlas_new)
 assert len(o)==len(n)==24 and set(o)==set(n)
 assert {k for k in o if o[k]!=n[k]}=={'cat_house_wall_tex','cat_house_roof_tex'}
 print('PASS 22 unchanged atlas arrays; only independent house wall/roof arrays differ')
if __name__=='__main__':compare()

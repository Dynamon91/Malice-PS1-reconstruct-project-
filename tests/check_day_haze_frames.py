"""Local flying-island background / cyan forms, independent native evidence.
Reference numeric samples compare visual motifs and color coverage, not
pixel alignment or an aggregate percentage of original-game fidelity.
"""
from pathlib import Path
import hashlib,json,re,sys
import numpy as np
from PIL import Image
from scipy.ndimage import label

root=Path(__file__).resolve().parents[1]
argv=sys.argv[1:]
def option(key,default):
 if key not in argv:return default
 i=argv.index(key);out=Path(argv[i+1]);del argv[i:i+2];return out
# A later model silhouette intentionally changes foreground pixels.
# Retain the exact old acceptance against its verified native archive.
capture_root=option('--capture-root',root/'build')
log_root=option('--log-root',root/'build')
def rgb(p):return np.asarray(Image.open(p).convert('RGB'),dtype=np.uint8)
def sha(x):return hashlib.sha256(x.tobytes()).hexdigest()
def measure(a):
 h,w=a.shape[:2];z=a[int(h*.15):int(h*.95),int(w*.03):int(w*.97)].astype(np.int16)
 r,g,b=z.transpose(2,0,1)
 fog=(r<25)&(g>55)&(g<120)&(b>150)&(b<240)&(b>g*1.6)
 cyan=(r<120)&(g>140)&(b>170)&(b>g*.95)
 c,n=label(cyan);cnt=np.bincount(c.ravel())[1:];cs=sorted(map(int,cnt[cnt>100]),reverse=True)
 return dict(area=fog.size,fog=int(fog.sum()),cyan=int(cyan.sum()),fog_rgb=list(map(int,np.median(z[fog],axis=0))),cyan_rgb=list(map(int,np.median(z[cyan],axis=0))),large_cyan=cs)
def tile_check():
 src=(root/'src/day_textures.h').read_text()
 m=re.search(r'day_atlas_tex\[\d+\].*?\{(.*?)\};',src,re.S)
 a=np.array([int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',m.group(1))],dtype=np.uint16).reshape(192,128)
 out=np.zeros((32,64),dtype=np.uint16)
 for y in range(32):
  t=(y*4096+15)//31;f=((t*t)>>12)*(3*4096-2*t)>>12
  for x in range(64):
   w=int(a[127-y*2,x]);r=((w&31)*(4096-f)+2048)>>12
   g=(((w>>5)&31)*(4096-f)+11*f+2048)>>12
   b=(((w>>10)&31)*(4096-f)+24*f+2048)>>12
   out[y,x]=r|(g<<5)|(b<<10)
 assert np.array_equal(out[0],a[127,:64])
 assert np.all(out[-1]==(11<<5)|(24<<10))
 h=2166136261
 for b in out.astype('<u2').tobytes():h=((h^b)*16777619)&0xffffffff
 assert h==0x59312910
 print('PASS 64x32 RGB555 cellular texture exact top row, fog-blue bottom row and FNV 59312910')
def verify():
 tile_check()
 samples=json.loads((root/'tests/day_haze_baseline.json').read_text())
 for fmt in ('exe','cue'):
  log=(log_root/f'test-horizon-{fmt}.log').read_text()
  assert 'HAZE level=4096 cutoff=720 columns=3 tiles=0 hash=59312910' in log
  assert 'ISLAND side=ca37217e support=ffffffff' in log
  assert 'PASS C daylight 600 VBlanks updates 150 max polygons 1439 overflow 0' in log
  m=re.search(r'HAZE transition (\d+) updates maximum step (\d+) of 4096, max polygons (\d+)',log)
  assert m and int(m[1])>=40 and int(m[2])<=150 and int(m[3])<=1439
  print(f'PASS {fmt}: smooth monotone haze in {m[1]} updates, max increment {m[2]}/4096; flight max polygons {m[3]}')
  m=re.search(r'HAZE orbit (\d+) shore views, (\d+) open views, max (\d+) forms, max polygons (\d+)',log)
  assert m and int(m[1])>0 and int(m[2])>0 and int(m[1])+int(m[2])==128 and int(m[3])==3 and int(m[4])<=1439
  print(f'PASS {fmt}: {m[1]} shore-facing views, {m[2]} open views, three visible cyan forms, {m[4]} max polygons')
  base=capture_root/f'horizon-{fmt}'
  total=0
  for n,v in samples['shore'].items():
   b=rgb(base/n);crop=b[145:240]
   assert sha(crop)==v['rgb_sha256'],(fmt,n)
   if argv:
    a=rgb(Path(argv[0])/n)
    assert np.array_equal(a[145:240],crop)
   total+=crop.shape[0]*crop.shape[1]
  assert total==152000
  print(f'PASS {fmt}: {total:,} actual lower-shore pixels unchanged in five pre-flight captures')
  for n,v in samples['haze'].items():
   b=rgb(base/n);s=measure(b);old=v['old'];ref=v['source']
   assert sha(b)==v['new_sha256'] and s==v['new'],(fmt,n,s)
   if argv:
    path=Path(argv[0])/n
    if n.startswith('day-horizon-'):path=Path(argv[0])/f'horizon-{fmt}'/n
    a=rgb(path);assert sha(a)==v['old_sha256'] and measure(a)==old
   for k in ('fog','cyan'):
    f=s[k]/s['area'];fo=old[k]/old['area'];fr=ref[k]/ref['area']
    assert abs(f-fr)<abs(fo-fr),(fmt,n,k,f,fo,fr)
    print(f'PASS {fmt} {n} {k} coverage on normalized ROI: {100*fo:.1f}% -> {100*f:.1f}% (reference motif {100*fr:.1f}%)')
   err=lambda p,k:int(np.abs(np.array(p[k])-ref[k]).sum())
   assert err(s,'fog_rgb')<err(old,'fog_rgb') and err(s,'fog_rgb')<=8
   assert s['large_cyan'] and s['large_cyan'][0]<old['large_cyan'][0]*.5
   if 'island-land' in n:
    assert len(s['large_cyan'])>=3 and err(s,'cyan_rgb')<err(old,'cyan_rgb')
   print(f'PASS {fmt} {n}: haze {old["fog_rgb"]} -> {s["fog_rgb"]}, target {ref["fog_rgb"]}; largest cyan patch {old["large_cyan"][0]} -> {s["large_cyan"][0]}')
if __name__=='__main__':verify()

"""Normal Alice widened eye texture, exact shared face-only support on native poses."""
from pathlib import Path
import argparse,hashlib,re,tempfile,subprocess,shutil
import numpy as np
from PIL import Image
from scipy.ndimage import label
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path);p.add_argument('neutral',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,required=True)
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--generator',type=Path,default=Path('tools/make_day_alice_eyes.py'))
p.add_argument('--old-harness',type=Path,required=True)
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
b,n=files(a.source_baseline),files(a.source_current)
assert set(n)==set(b) and {k for k in b if b[k]!=n[k]}=={'day_alice_textures.h'}
s=(a.source_baseline/'day_alice_textures.h').read_text();t=(a.source_current/'day_alice_textures.h').read_text()
assert s[s.index('static const uint16_t day_bat_wood'):]==t[t.index('static const uint16_t day_bat_wood'):]
def arr(s,name):
 i=s.index('static const uint16_t '+name);j=s.index('};',i)
 return [int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',s[i:j])]
for name,count in [('day_alice_face',841),('day_alice_blink',423)]:
 x,y=arr(s,name),arr(t,name);assert len(x)==len(y)==4096 and 0 not in x and 0 not in y
 assert sum(u!=v for u,v in zip(x,y))==count
def neutral_words(s):
 for name in ('day_alice_face','day_alice_blink'):
  i=s.index('static const uint16_t '+name);j=s.index('};',i)
  s=s[:i]+re.sub(r'0x[0-9a-f]{4}','0x7c1f',s[i:j])+s[j:]
 return s
assert neutral_words(s)==neutral_words(t)==(a.neutral.parent/'src/day_alice_textures.h').read_text()
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
gen=a.generator.resolve()
with tempfile.TemporaryDirectory() as d:
 d=Path(d);(d/'src').mkdir();(d/'build').mkdir()
 shutil.copy2(a.source_baseline/'day_alice_textures.h',d/'src')
 subprocess.run(['python',str(gen)],cwd=d,check=True)
 assert (d/'src/day_alice_textures.h').read_bytes()==(a.source_current/'day_alice_textures.h').read_bytes()
 subprocess.run(['python',str(gen)],cwd=d,check=True)
 assert (d/'src/day_alice_textures.h').read_bytes()==(a.source_current/'day_alice_textures.h').read_bytes()
print('PASS only 841 face and423 blink words change, opaque; geometry and Bat materials byte-exact, deterministic generation and common neutral diagnostic')
def img(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def lines(d,tag):return [x for x in (d/'trace.log').read_text().splitlines() if x.startswith(tag)]
def support(ds,full_suite=False):
 sets=[{f.name for f in r.glob('*.ppm')} for r in ds]
 if full_suite:
  # The clean diagnostic contains exactly the controller suite output;
  # main build also retains independent cat/day/witch side-route shots.
  assert len(sets[2])==332 and sets[2]<=sets[0] and sets[2]<=sets[1]
  fs=[ds[0]/n for n in sorted(sets[2])]
 else:
  assert all(z==sets[0] for z in sets)
  fs=sorted(ds[0].glob('*.ppm'))
 assert fs
 changed=pixels=0
 for f in fs:
  x,y,u=[img(r/f.name) for r in ds]
  m=np.any(x!=y,axis=2);so=np.any(x!=u,axis=2);sn=np.any(y!=u,axis=2)
  assert not np.any(m&~(so|sn)),f
  changed+=int(m.any());pixels+=int(m.sum())
 return len(fs),changed,pixels
data=[('winglate',{'WINGLATE ':68,'WINGLATEBENCH ':1},(68,0,0)),('wingmodel',{'WINGMODEL ':67,'WINGBENCH ':1,'WINGSTRESS ':1},(67,1,21)),('escortpacket',{'PACKET ':2816},(352,247,66334)),('escortfirstpacket',{'PACKET ':256},(32,22,7455)),('sandplant',{'SANDPACKET ':256},(23,16,4634)),('sandrock',{'SANDROCKPACKET ':256},(21,12,3236)),('sandlight',{'SANDLIGHTPACKET ':256},(25,16,3325)),('firecorridor',{'FIREPACKET ':512},(58,25,9037)),('fireleaf',{'FIRELEAFPACKET ':256},(31,10,2228)),('fireoverhead',{'FIREOVERHEADPACKET ':256},(38,13,3857)),('mooncorridor',{'MOONPACKET ':768},(56,34,19330)),('humanexact',{'HUMANEXACT ':8},(8,6,2161)),('humanwalk',{'HUMANWALK ':31},(31,28,7351)),('moonload',{'MOONLOAD ':3,'MOONPHASE ':6},(9,0,0)),('sandrocklate',{'SANDROCKLATE ':12},(12,7,396)),('fireboundary',{'FIREBOUNDARY ':24},(24,4,755)),('witchactor',{'WACTOR ':12},(12,0,0)),('witch-idle',{'WDIALOG ':32},(32,0,0)),('riddlepose',{'RIDDLEPOSE ':455,'RIDDLEEND ':1},(409,0,0))]
roots=[a.baseline,a.capture_root,a.neutral]
for fmt in ('exe','cue'):
 for r in roots:
  assert sum(l.startswith('PASS') for l in (r/f'test-{fmt}.log').read_text().splitlines())==240
 total=[0,0,0]
 for mode,tags,expected in data:
  ds=[r/f'{mode}-{fmt}' for r in roots]
  for tag,num in tags.items():
   ls=[lines(r,tag) for r in ds];assert all(x==ls[0] for x in ls) and len(ls[0])==num,(mode,tag)
  got=support(ds);assert got==expected,(fmt,mode,got)
  total=[x+y for x,y in zip(total,got)]
  print(f'PASS {fmt}: {mode} {got[0]} views, {got[1]} changed/{got[2]} pixels solely face support, native records exact')
 assert total==[1308,441,130120]
 print(f'PASS {fmt}:1308 route views,441 changed,130120 face-only pixels; all gameplay/packet records exact')
assert support(roots,full_suite=True)==(332,83,14758)
print('PASS 332 matching full-suite views,83 changed14758 face-only pixels;249 exact')
# Selected human front view directional iris component cue.
def green_components(root):
 im=img(root/'humanexact-exe/humanexact-4.ppm');v=im[82:116,141:181]
 m=(v[:,:,1]>v[:,:,0]*1.18)&(v[:,:,1]>v[:,:,2]*1.25)&(v[:,:,1]>45)
 l,n=label(m);out=[]
 for i in range(1,n+1):
  y,x=np.where(l==i)
  if len(x)>1:out.append((len(x),int(x.min()+141),int(y.min()+82),int(x.max()+141),int(y.max()+82)))
 return sorted(out,reverse=True)
old,new=green_components(a.baseline),green_components(a.capture_root)
assert old[0]==(48,169,94,177,107) and new[:2]==[(70,142,93,153,107),(65,168,95,178,107)]
print('PASS native green iris components broader and more coherent, source directional cue only')

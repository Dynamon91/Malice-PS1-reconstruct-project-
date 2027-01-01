"""Bat olive shaft tile only, exact shared neutral shaft diagnostic."""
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
p.add_argument('--generator',type=Path,default=Path('tools/make_bat_olive_shaft.py'))
p.add_argument('--old-harness',type=Path,required=True)
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
b,n=files(a.source_baseline),files(a.source_current)
assert set(n)==set(b) and {k for k in b if b[k]!=n[k]}=={'day_alice_clothing_texture.h'}
s=(a.source_baseline/'day_alice_clothing_texture.h').read_text();t=(a.source_current/'day_alice_clothing_texture.h').read_text()
def arr(s):return [int(x,16) for x in re.findall(r'0x[0-9a-f]{4}',s)]
x,y=arr(s),arr(t)
assert len(x)==len(y)==4096 and 0 not in x and 0 not in y
changed={i for i,(u,v) in enumerate(zip(x,y)) if u!=v}
assert changed=={j*64+i for j in range(32,64) for i in range(48,64)}
def neutral_words(s):
 p=0
 def fn(m):
  nonlocal p
  i=p;p+=1
  return '0x7c1f' if i%64>=48 and i//64>=32 else m.group()
 t=re.sub(r'0x[0-9a-f]{4}',fn,s);assert p==4096;return t
assert neutral_words(s)==neutral_words(t)==(a.neutral.parent/'src/day_alice_clothing_texture.h').read_text()
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
gen=a.generator.resolve()
with tempfile.TemporaryDirectory() as d:
 d=Path(d);(d/'src').mkdir();(d/'build').mkdir()
 shutil.copy2(a.source_baseline/'day_alice_clothing_texture.h',d/'src')
 subprocess.run(['python',str(gen)],cwd=d,check=True)
 assert (d/'src/day_alice_clothing_texture.h').read_bytes()==(a.source_current/'day_alice_clothing_texture.h').read_bytes()
 subprocess.run(['python',str(gen)],cwd=d,check=True)
 assert (d/'src/day_alice_clothing_texture.h').read_bytes()==(a.source_current/'day_alice_clothing_texture.h').read_bytes()
print('PASS only 512 RGB555 shaft panel words change, opaque; all 3584 other clothing/boot words, geometry and other materials byte-exact, deterministic generation and common neutral diagnostic')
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
data=[('winglate',{'WINGLATE ':68,'WINGLATEBENCH ':1}),('wingmodel',{'WINGMODEL ':67,'WINGBENCH ':1,'WINGSTRESS ':1}),('escortpacket',{'PACKET ':2816}),('escortfirstpacket',{'PACKET ':256}),('sandplant',{'SANDPACKET ':256}),('sandrock',{'SANDROCKPACKET ':256}),('sandlight',{'SANDLIGHTPACKET ':256}),('firecorridor',{'FIREPACKET ':512}),('fireleaf',{'FIRELEAFPACKET ':256}),('fireoverhead',{'FIREOVERHEADPACKET ':256}),('mooncorridor',{'MOONPACKET ':768}),('humanexact',{'HUMANEXACT ':8}),('humanwalk',{'HUMANWALK ':31}),('moonload',{'MOONLOAD ':3,'MOONPHASE ':6}),('sandrocklate',{'SANDROCKLATE ':12}),('fireboundary',{'FIREBOUNDARY ':24}),('witchactor',{'WACTOR ':12}),('witch-idle',{'WDIALOG ':32}),('riddlepose',{'RIDDLEPOSE ':455,'RIDDLEEND ':1})]
expected={'winglate': (68, 0, 0), 'wingmodel': (67, 0, 0), 'escortpacket': (352, 264, 69765), 'escortfirstpacket': (32, 28, 7940), 'sandplant': (23, 0, 0), 'sandrock': (21, 0, 0), 'sandlight': (25, 0, 0), 'firecorridor': (58, 0, 0), 'fireleaf': (31, 0, 0), 'fireoverhead': (38, 0, 0), 'mooncorridor': (56, 43, 19261), 'humanexact': (8, 7, 2260), 'humanwalk': (31, 31, 12306), 'moonload': (9, 1, 77), 'sandrocklate': (12, 0, 0), 'fireboundary': (24, 0, 0), 'witchactor': (12, 0, 0), 'witch-idle': (32, 0, 0), 'riddlepose': (409, 0, 0)}
roots=[a.baseline,a.capture_root,a.neutral]
for fmt in ('exe','cue'):
 for r in roots:
  assert sum(l.startswith('PASS') for l in (r/f'test-{fmt}.log').read_text().splitlines())==240
 total=[0,0,0]
 for mode,tags in data:
  ds=[r/f'{mode}-{fmt}' for r in roots]
  for tag,num in tags.items():
   ls=[lines(r,tag) for r in ds];assert all(x==ls[0] for x in ls) and len(ls[0])==num,(mode,tag)
  got=support(ds);assert got==expected[mode],(fmt,mode,got)
  total=[x+y for x,y in zip(total,got)]
  print(f'PASS {fmt}: {mode} {got[0]} views, {got[1]} changed/{got[2]} pixels shaft diagnostic support, native records exact')
 assert total==[1308,374,111609]
 print(f'PASS {fmt}: route totals {total}; all gameplay/packet records exact')
assert support(roots,full_suite=True)==(332,162,17466)
print('PASS 332 matching controller-suite views,162 changed17466 pixels,170 exact')

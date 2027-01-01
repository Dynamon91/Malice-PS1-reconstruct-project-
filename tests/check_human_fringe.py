"""Normal Alice independently tapered forehead locks, exact shared face diagnostic."""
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
p.add_argument('--generator',type=Path,default=Path('tools/make_day_alice_fringe.py'))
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
for name,count in [('day_alice_face',1367),('day_alice_blink',1370)]:
 x,y=arr(s,name),arr(t,name);assert len(x)==len(y)==4096 and 0 not in x and 0 not in y
 assert sum(u!=v for u,v in zip(x,y))==count
 assert max(i//64 for i,(u,v) in enumerate(zip(x,y)) if u!=v)==32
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
print('PASS only 1367 face and1370 blink words in rows0–32 change, opaque; geometry and Bat materials byte-exact, deterministic generation and common neutral diagnostic')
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
expected={'winglate': (68, 43, 120), 'wingmodel': (67, 60, 218), 'escortpacket': (352, 282, 73045), 'escortfirstpacket': (32, 27, 7563), 'sandplant': (23, 23, 4948), 'sandrock': (21, 19, 3479), 'sandlight': (25, 22, 3952), 'firecorridor': (58, 52, 9516), 'fireleaf': (31, 28, 3466), 'fireoverhead': (38, 35, 4593), 'mooncorridor': (56, 48, 20938), 'humanexact': (8, 6, 2217), 'humanwalk': (31, 31, 11288), 'moonload': (9, 1, 53), 'sandrocklate': (12, 11, 517), 'fireboundary': (24, 23, 1632), 'witchactor': (12, 0, 0), 'witch-idle': (32, 0, 0), 'riddlepose': (409, 0, 0)}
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
  print(f'PASS {fmt}: {mode} {got[0]} views, {got[1]} changed/{got[2]} pixels solely face support, native records exact')
 assert total==[1308,711,147545]
 print(f'PASS {fmt}: route totals {total}; all gameplay/packet records exact')
assert support(roots,full_suite=True)==(332,213,20811)
print('PASS 332 matching controller-suite views,213 changed20811 pixels,119 exact')

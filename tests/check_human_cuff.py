"""Normal Alice independently tapered pale forearm cuff, native route regression."""
from pathlib import Path
import argparse,hashlib,re
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path);p.add_argument('omitted',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,required=True)
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,required=True)
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
b,n=files(a.source_baseline),files(a.source_current)
assert set(n)==set(b) and {k for k in b if b[k]!=n[k]}=={'day_alice_model.h'}
def off(s):
 if 'static void day_a_forearm(' in s:
  i=s.index('/* C730 and user-10/11 show ivory glove material');j=s.index('static void day_a_body(',i)
  s=s[:i]+s[j:];o='day_a_forearm(elbow,wrist);'
 else:o='a_limb(elbow,wrist,6,5,0xebaa72);'
 assert s.count(o)==1
 return s.replace(o,'/* forearm omitted for diagnostic */')
assert off((a.source_baseline/'day_alice_model.h').read_text())==off((a.source_current/'day_alice_model.h').read_text())==(a.omitted.parent/'src/day_alice_model.h').read_text()
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
print('PASS source limited to forearm drawing, common omitted source exact; other mesh/texture/animation/control code unchanged')
def img(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def lines(d,tag):return [x for x in (d/'trace.log').read_text().splitlines() if x.startswith(tag)]
def capture(ds,names=None):
 sets=[{f.name for f in r.glob('*.ppm')} for r in ds]
 if names is None:
  assert sets[0]==sets[1];names=sets[0]
 else:assert names<=sets[0] and names<=sets[1]
 cnt=[int(np.any(img(ds[0]/n)!=img(ds[1]/n),axis=2).sum()) for n in sorted(names)]
 return len(cnt),sum(c>0 for c in cnt),sum(cnt),max(cnt)
data=[('winglate',{'WINGLATE ':68,'WINGLATEBENCH ':1}),('wingmodel',{'WINGMODEL ':67,'WINGBENCH ':1,'WINGSTRESS ':1}),('escortpacket',{'PACKET ':2816}),('escortfirstpacket',{'PACKET ':256}),('sandplant',{'SANDPACKET ':256}),('sandrock',{'SANDROCKPACKET ':256}),('sandlight',{'SANDLIGHTPACKET ':256}),('firecorridor',{'FIREPACKET ':512}),('fireleaf',{'FIRELEAFPACKET ':256}),('fireoverhead',{'FIREOVERHEADPACKET ':256}),('mooncorridor',{'MOONPACKET ':768}),('humanexact',{'HUMANEXACT ':8}),('humanwalk',{'HUMANWALK ':31}),('moonload',{'MOONLOAD ':3,'MOONPHASE ':6}),('sandrocklate',{'SANDROCKLATE ':12}),('fireboundary',{'FIREBOUNDARY ':24}),('witchactor',{'WACTOR ':12}),('witch-idle',{'WDIALOG ':32}),('riddlepose',{'RIDDLEPOSE ':455,'RIDDLEEND ':1})]
expected={'winglate': (68, 0, 0, 0), 'wingmodel': (67, 0, 0, 0), 'escortpacket': (352, 253, 7786, 95), 'escortfirstpacket': (32, 26, 952, 87), 'sandplant': (23, 20, 1012, 124), 'sandrock': (21, 21, 1001, 119), 'sandlight': (25, 24, 957, 120), 'firecorridor': (58, 57, 3504, 171), 'fireleaf': (31, 27, 1278, 120), 'fireoverhead': (38, 38, 1879, 160), 'mooncorridor': (56, 42, 3124, 158), 'humanexact': (8, 8, 251, 52), 'humanwalk': (31, 30, 165, 31), 'moonload': (9, 1, 54, 54), 'sandrocklate': (12, 12, 251, 84), 'fireboundary': (24, 23, 866, 85), 'witchactor': (12, 0, 0, 0), 'witch-idle': (32, 0, 0, 0), 'riddlepose': (409, 0, 0, 0)}
roots=[a.baseline,a.capture_root]
for fmt in ('exe','cue'):
 for r in roots:assert sum(l.startswith('PASS') for l in (r/f'test-{fmt}.log').read_text().splitlines())==240
 total=np.zeros(4,dtype=np.int64)
 for mode,tags in data:
  ds=[r/f'{mode}-{fmt}' for r in roots]
  for tag,num in tags.items():
   ls=[lines(r,tag) for r in ds];normal=lambda x:re.sub(r"\b(packetbytes|bytes|peak|polys) \d+",r"\1 <render-work>",x)
   assert len(ls[0])==len(ls[1])==num and list(map(normal,ls[0]))==list(map(normal,ls[1])),(fmt,mode,tag)
   if tag.endswith("PACKET ") or tag=="PACKET ":
    peak=max([int(v) for x in ls[1] for v in re.findall(r"\b(?:packetbytes|bytes) (\d+)",x)] or [0]);assert peak<=114688,(fmt,mode,peak)
    if mode=="escortpacket":assert peak==101272
   for line in ls[1]:
    for val in re.findall(r"\b(?:drop|overflow) (\d+)",line):assert int(val)==0,(fmt,mode,line)
   for line in ls[0]:
    for val in re.findall(r'\b(?:drop|overflow) (\d+)',line):assert int(val)==0,(fmt,mode,line)
  got=capture(ds);assert got==expected[mode],(fmt,mode,got)
  total+=got
  print(f'PASS {fmt}: {mode} {got}, native gameplay records exact except render-work counters')
 assert tuple(total)==(1308,582,23080,1460)
 print(f'PASS {fmt}: route totals {total.tolist()}; gameplay records exact except render-work counters')
 ds=[r/f'humanexact-{fmt}' for r in roots]+[a.omitted/f'humanexact-{fmt}']
 old,new,omit=[lines(r,'HUMANEXACT ') for r in ds];normal=lambda x:re.sub(r'\bpolys \d+','polys <render-work>',x)
 assert list(map(normal,old))==list(map(normal,omit))
 for i,want in enumerate([31,44,46,52,45,28,3,2]):
  f=f'humanexact-{i}.ppm';x,y,u=[img(r/f) for r in ds]
  diff=np.any(x!=y,2);support=np.any(x!=u,2)|np.any(y!=u,2)
  yy,xx=np.where(support);assert diff.sum()==want
  assert xx.min()>=138 and xx.max()<=179 and yy.min()>=116 and yy.max()<=149
 print(f'PASS {fmt}: 8 absolute-frame orbit views; old/new/common-omitted support restricted to forearm region')
# Actual suite output names pinned from the independently clean current candidate
# when invoked on the main build, which also retains other side-route shots.
names={f.name for f in (a.capture_root if len(list(a.capture_root.glob('*.ppm')))==332 else a.baseline).glob('*.ppm')}
if len(names)!=332:
 names=set(Path(__file__).with_name('human_cuff_suite_v147.txt').read_text().splitlines())
assert len(names)==332
assert capture(roots,names)==(332,184,4994,111)
print('PASS 332 actual root views 184 changed4994 pixels, max111,148 exact')

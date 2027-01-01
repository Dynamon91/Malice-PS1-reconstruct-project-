"""Normal Alice compact angular ponytail mesh, exact native route regression."""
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
 i=s.index('static void day_a_tail(');j=s.index('static Pos day_bat_point(',i)
 s=s[:i]+s[j:];o=' for(int side=-1;side<=1;side+=2)day_a_tail(side,bob,hair*side/2,lean);'
 assert s.count(o)==1
 return s.replace(o,' /* tails omitted for diagnostic */')
assert off((a.source_baseline/'day_alice_model.h').read_text())==off((a.source_current/'day_alice_model.h').read_text())==(a.omitted.parent/'src/day_alice_model.h').read_text()
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
print('PASS source limited to ponytail function, common omitted source exact; other mesh/texture/animation/control code unchanged')
def img(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def lines(d,tag):return [x for x in (d/'trace.log').read_text().splitlines() if x.startswith(tag)]
def capture(ds,names=None):
 sets=[{f.name for f in r.glob('*.ppm')} for r in ds]
 if names is None:
  assert sets[0]==sets[1];names=sets[0]
 else:assert names<=sets[0] and names<=sets[1]
 cnt=[int(np.any(img(ds[0]/n)!=img(ds[1]/n),axis=2).sum()) for n in sorted(names)]
 return len(cnt),sum(c>0 for c in cnt),sum(cnt),max(cnt)
data=[('winglate',{'WINGLATE ':68,'WINGLATEBENCH ':1},(68,0,0,0)),('wingmodel',{'WINGMODEL ':67,'WINGBENCH ':1,'WINGSTRESS ':1},(67,0,0,0)),('escortpacket',{'PACKET ':2816},(352,332,666285,5642)),('escortfirstpacket',{'PACKET ':256},(32,30,68616,5412)),('sandplant',{'SANDPACKET ':256},(23,23,42599,4255)),('sandrock',{'SANDROCKPACKET ':256},(21,21,35944,4382)),('sandlight',{'SANDLIGHTPACKET ':256},(25,25,34972,4219)),('firecorridor',{'FIREPACKET ':512},(58,56,111970,5527)),('fireleaf',{'FIRELEAFPACKET ':256},(31,31,54965,5025)),('fireoverhead',{'FIREOVERHEADPACKET ':256},(38,37,59427,5449)),('mooncorridor',{'MOONPACKET ':768},(56,50,197904,8044)),('humanexact',{'HUMANEXACT ':8},(8,8,19270,3196)),('humanwalk',{'HUMANWALK ':31},(31,31,57229,3147)),('moonload',{'MOONLOAD ':3,'MOONPHASE ':6},(9,1,3911,3911)),('sandrocklate',{'SANDROCKLATE ':12},(12,12,9015,4208)),('fireboundary',{'FIREBOUNDARY ':24},(24,24,29457,2264)),('witchactor',{'WACTOR ':12},(12,0,0,0)),('witch-idle',{'WDIALOG ':32},(32,0,0,0)),('riddlepose',{'RIDDLEPOSE ':455,'RIDDLEEND ':1},(409,0,0,0))]
roots=[a.baseline,a.capture_root]
for fmt in ('exe','cue'):
 for r in roots:assert sum(l.startswith('PASS') for l in (r/f'test-{fmt}.log').read_text().splitlines())==240
 total=np.zeros(4,dtype=np.int64)
 for mode,tags,expected in data:
  ds=[r/f'{mode}-{fmt}' for r in roots]
  for tag,num in tags.items():
   ls=[lines(r,tag) for r in ds];assert len(ls[0])==num and ls[0]==ls[1],(fmt,mode,tag)
   for line in ls[0]:
    for val in re.findall(r'\b(?:drop|overflow) (\d+)',line):assert int(val)==0,(fmt,mode,line)
  got=capture(ds);assert got==expected,(fmt,mode,got)
  total+=got
  print(f'PASS {fmt}: {mode} {got}, all native records exact')
 assert tuple(total)==(1308,681,1391564,64681)
 print(f'PASS {fmt}:1308 route views,681 changed,1391564 pixels; all gameplay/packet records exact')
 ds=[r/f'humanexact-{fmt}' for r in roots]+[a.omitted/f'humanexact-{fmt}']
 old,new,omit=[lines(r,'HUMANEXACT ') for r in ds];normal=lambda x:re.sub(r'\bpolys \d+','polys <render-work>',x)
 assert list(map(normal,old))==list(map(normal,omit))
 for i,want in enumerate([3147,3196,1710,2147,2069,2202,1618,3181]):
  f=f'humanexact-{i}.ppm';x,y,u=[img(r/f) for r in ds]
  diff=np.any(x!=y,2);support=np.any(x!=u,2)|np.any(y!=u,2)
  yy,xx=np.where(support);assert diff.sum()==want
  assert xx.min()>=99 and xx.max()<=219 and yy.min()>=37 and yy.max()<=107
 print(f'PASS {fmt}: 8 absolute-frame orbit views; old/new/common-omitted support restricted to head region')
# Actual suite output names pinned from the independently clean current candidate
# when invoked on the main build, which also retains other side-route shots.
names={f.name for f in (a.capture_root if len(list(a.capture_root.glob('*.ppm')))==332 else a.baseline).glob('*.ppm')}
if len(names)!=332:
 names=set(Path(__file__).with_name('human_tail_suite_v144.txt').read_text().splitlines())
assert len(names)==332 and capture(roots,names)==(332,200,255922,3914)
print('PASS 332 actual root views 200 changed/255922 pixels, maximum3914,132 exact')

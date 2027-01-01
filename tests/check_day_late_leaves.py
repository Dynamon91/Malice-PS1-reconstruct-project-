"""Late meadow broad leaves: source-only visual addition; native orbit and actor visibility."""
from pathlib import Path
import argparse,hashlib,re
import numpy as np
from PIL import Image
p=argparse.ArgumentParser()
p.add_argument('baseline',type=Path);p.add_argument('late_baseline',type=Path)
p.add_argument('old_actor_off',type=Path);p.add_argument('new_actor_off',type=Path)
p.add_argument('--capture-root',type=Path,default=Path('build'))
p.add_argument('--source-baseline',type=Path,required=True)
p.add_argument('--source-current',type=Path,default=Path('src'))
p.add_argument('--old-harness',type=Path,required=True)
p.add_argument('--new-harness',type=Path,default=Path('tests/psx_harness.c'))
a=p.parse_args()
def files(d):return {x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in d.iterdir() if x.is_file()}
b,n=files(a.source_baseline),files(a.source_current)
assert set(n)==set(b) and {k for k in b if b[k]!=n[k]}=={'day_scene.h'}
s=(a.source_baseline/'day_scene.h').read_text();t=(a.source_current/'day_scene.h').read_text()
i=t.index('/* C715/C728: broad folded leaves');j=t.index('static void day_leaf_border(',i)
u=t[:i]+t[j:]
add='''\n if(player.z>3500){
  day_late_leaf_clump(815,4150,80,31);
  day_late_leaf_clump(1365,4080,75,35);
  day_late_leaf_clump(1350,4350,88,39);
 }
'''
assert u.count(add)==1 and u.replace(add,'',1)==s
for q,root in [(s,a.old_actor_off),(t,a.new_actor_off)]:
 assert q.replace(' alice_draw();',' /* actor omitted in day render diagnostic */')==(root.parent/'src/day_scene.h').read_text()
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
# Conservative maximum blade reach 1.22 x scale lies on existing rectangular bank.
for x,z,sc in [(815,4150,80),(1365,4080,75),(1350,4350,88)]:
 rad=(sc*122+99)//100
 assert 710<=x-rad and x+rad<=1460 and 3980<=z-rad and z+rad<=4460
print('PASS only new late leaf renderer/calls, removal restores prior source exactly, all conservative footprints on existing bank')
def img(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def lines(d,tag):return [x for x in (d/'trace.log').read_text().splitlines() if x.startswith(tag)]
def normal(x):return re.sub(r'\b(packetbytes|bytes|peak|polys) \d+',r'\1 <render-work>',x)
data=[('winglate',{'WINGLATE ':68,'WINGLATEBENCH ':1}),('wingmodel',{'WINGMODEL ':67,'WINGBENCH ':1,'WINGSTRESS ':1}),('escortpacket',{'PACKET ':2816}),('escortfirstpacket',{'PACKET ':256}),('sandplant',{'SANDPACKET ':256}),('sandrock',{'SANDROCKPACKET ':256}),('sandlight',{'SANDLIGHTPACKET ':256}),('firecorridor',{'FIREPACKET ':512}),('fireleaf',{'FIRELEAFPACKET ':256}),('fireoverhead',{'FIREOVERHEADPACKET ':256}),('mooncorridor',{'MOONPACKET ':768}),('humanexact',{'HUMANEXACT ':8}),('humanwalk',{'HUMANWALK ':31}),('moonload',{'MOONLOAD ':3,'MOONPHASE ':6}),('sandrocklate',{'SANDROCKLATE ':12}),('fireboundary',{'FIREBOUNDARY ':24}),('witchactor',{'WACTOR ':12}),('witch-idle',{'WDIALOG ':32}),('riddlepose',{'RIDDLEPOSE ':455,'RIDDLEEND ':1})]
for fmt in ('exe','cue'):
 for r in (a.baseline,a.capture_root):assert sum(l.startswith('PASS') for l in (r/f'test-{fmt}.log').read_text().splitlines())==240
 total=0
 for mode,tags in data:
  old,new=[r/f'{mode}-{fmt}' for r in (a.baseline,a.capture_root)]
  for tag,num in tags.items():
   x,y=lines(old,tag),lines(new,tag);assert len(x)==len(y)==num
   assert list(map(normal,x))==list(map(normal,y)),(fmt,mode,tag)
   if mode not in {'humanexact','humanwalk'}:assert x==y,(fmt,mode,tag)
  names={p.name for p in old.glob('*.ppm')};assert names=={p.name for p in new.glob('*.ppm')}
  for n in names:assert (old/n).read_bytes()==(new/n).read_bytes(),(fmt,mode,n)
  total+=len(names)
 assert total==1308
 print(f'PASS {fmt}: all1308 prior route views exact, gameplay records exact, only early human render-work counters may differ')
 roots=[r/f'daylateleaves-{fmt}'for r in (a.late_baseline,a.capture_root,a.old_actor_off,a.new_actor_off)]
 traces=[lines(r,'DAYLATELEAVES ')for r in roots]
 assert all(len(t)==256 and list(map(normal,t))==list(map(normal,traces[0]))for t in traces)
 peaks=[lines(r,'DAYLATELEAVESPEAK ')for r in roots]
 assert peaks[0]==['DAYLATELEAVESPEAK 0 bytes 57220 drop 0','DAYLATELEAVESPEAK 1 bytes 53492 drop 0']
 assert peaks[1]==['DAYLATELEAVESPEAK 0 bytes 59180 drop 0','DAYLATELEAVESPEAK 1 bytes 54948 drop 0']
 for trace in traces:
  assert all(t.endswith('drop 0')for t in trace)
 names={p.name for p in roots[0].glob('*.ppm')};assert len(names)==32 and all(names=={p.name for p in r.glob('*.ppm')}for r in roots)
 changed=total=peak=actor=cyan=0
 for n in sorted(names):
  x,y,u,v=[img(r/n)for r in roots];diff=np.any(x!=y,2)
  o=np.any(x!=u,2);q=np.any(y!=v,2)
  assert np.array_equal(o,q) and not np.any(diff&o),(fmt,n)
  c=(x[:,:,2]>=130)&(x[:,:,1]>=90)&(x[:,:,0]<80)&(x[:,:,2]>x[:,:,1]*1.07)
  assert not np.any(diff&c),(fmt,n)
  changed+=int(diff.any());total+=int(diff.sum());peak=max(peak,int(diff.sum()));actor+=int(o.sum());cyan+=int(c.sum())
 assert (changed,total,peak,actor,cyan)==(32,47291,3532,148193,409551)
 print(f'PASS {fmt}: 256 late orbit updates, 32 views/47291 leaf-local changes; all148193 rider pixels and409551 bright cyan/blue mask pixels retained; 59180/54948 peaks zero rejects')
names=set(Path(__file__).with_name('day_late_leaves_suite_v151.txt').read_text().splitlines())
assert len(names)==332 and all(names<={p.name for p in r.glob('*.ppm')}for r in (a.baseline,a.capture_root))
cnt={n:int(np.any(img(a.baseline/n)!=img(a.capture_root/n),2).sum())for n in names}
expected={'day-cliff-approach.ppm':887,'day-foe-approach.ppm':213,'day-foe-cleared.ppm':587,'day-foe-fragments.ppm':515,'day-foe-recoil.ppm':245,'day-grass-key.ppm':1108,'day-health2.ppm':290,'day-health3.ppm':288,'day-health4.ppm':237,'day-skull-approach.ppm':100,'day-skull-eye.ppm':93}
assert {n:v for n,v in cnt.items() if v}==expected
assert sum(cnt.values())==4563
print('PASS 332 matching controller-suite views,11 late views changed4563 pixels,321 unchanged')

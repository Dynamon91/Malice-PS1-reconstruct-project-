"""Normal Alice pale angular hands; actual native pose and rendering regression."""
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
s=(a.source_baseline/'day_alice_model.h').read_text();t=(a.source_current/'day_alice_model.h').read_text()
i=t.index('/* C730 and user-10/11: small pale angular hand');j=t.index('static void day_a_body(',i)
assert s.replace('  a_ell(wrist.x,wrist.y,wrist.z,8,8,8,0xffd392);','  /* hand omitted for support diagnostic */')==(t[:i]+t[j:]).replace('  day_a_hand(wrist,side,side>0&&!sand_mode&&!fire_mode);','  /* hand omitted for support diagnostic */')==(a.omitted.parent/'src/day_alice_model.h').read_text()
assert a.old_harness.read_bytes()==a.new_harness.read_bytes()
print('PASS source limited to hand drawing; omitted source identical; wrist, grip, controls, animation and all other assets unchanged')
def img(f):return np.array(Image.open(f).convert('RGB')).astype(np.int32)
def lines(d,tag):return [x for x in (d/'trace.log').read_text().splitlines() if x.startswith(tag)]
def normal(x):return re.sub(r'\b(packetbytes|bytes|peak|polys) \d+',r'\1 <render-work>',x)
def capture(ds):
 fs=sorted(ds[0].glob('*.ppm')); assert fs
 sets=[{f.name for f in r.glob('*.ppm')} for r in ds]
 assert all(z==sets[0] for z in sets)
 changed=pixels=omitted_old=omitted_new=extent=0
 for f in fs:
  x,y,u=[img(r/f.name) for r in ds]
  m=np.any(x!=y,axis=2);so=np.any(x!=u,axis=2);sn=np.any(y!=u,axis=2)
  changed+=int(m.any());pixels+=int(m.sum());omitted_old+=int(so.sum());omitted_new+=int(sn.sum())
  extent=max(extent,int((so|sn).sum()))
  # Bound the independent omission diagnostic to a small fraction of 320x240
  # even on closest camera views; this is NOT a total-game fidelity metric.
  assert (so|sn).sum() < 2500,(f,int((so|sn).sum()))
 return len(fs),changed,pixels,omitted_old,omitted_new,extent
data=[('winglate',{'WINGLATE ':68,'WINGLATEBENCH ':1}),('wingmodel',{'WINGMODEL ':67,'WINGBENCH ':1,'WINGSTRESS ':1}),('escortpacket',{'PACKET ':2816}),('escortfirstpacket',{'PACKET ':256}),('sandplant',{'SANDPACKET ':256}),('sandrock',{'SANDROCKPACKET ':256}),('sandlight',{'SANDLIGHTPACKET ':256}),('firecorridor',{'FIREPACKET ':512}),('fireleaf',{'FIRELEAFPACKET ':256}),('fireoverhead',{'FIREOVERHEADPACKET ':256}),('mooncorridor',{'MOONPACKET ':768}),('humanexact',{'HUMANEXACT ':8}),('humanwalk',{'HUMANWALK ':31}),('moonload',{'MOONLOAD ':3,'MOONPHASE ':6}),('sandrocklate',{'SANDROCKLATE ':12}),('fireboundary',{'FIREBOUNDARY ':24}),('witchactor',{'WACTOR ':12}),('witch-idle',{'WDIALOG ':32}),('riddlepose',{'RIDDLEPOSE ':455,'RIDDLEEND ':1})]
roots=[a.baseline,a.capture_root,a.omitted]
for fmt in ('exe','cue'):
 for r in roots:
  assert sum(l.startswith('PASS') for l in (r/f'test-{fmt}.log').read_text().splitlines())==240
 total=[0,0,0,0,0,0]
 for mode,tags in data:
  ds=[r/f'{mode}-{fmt}' for r in roots]
  for tag,num in tags.items():
   ls=[lines(r,tag) for r in ds]
   assert len(ls[0])==len(ls[1])==num
   # Omission removes render work and in this route changes one guest
   # update. The two actual versions remain phase/state-identical; all
   # independently captured camera views are still byte exact.
   if mode=='riddlepose':
    assert len(ls[2])==(456 if tag=='RIDDLEPOSE ' else 1)
    assert [normal(v) for v in ls[1]]==[normal(v) for v in ls[0]]
   else:
    assert len(ls[2])==num
    assert all([normal(v) for v in x]==[normal(v) for v in ls[0]] for x in ls),(fmt,mode,tag)
   if mode in {'winglate','wingmodel','moonload','witchactor','witch-idle'}: assert all(x==ls[0] for x in ls),(fmt,mode,tag)
   for L in ls:
    for line in L:
     for field,val in re.findall(r'\b(drop|overflow) (\d+)',line):assert int(val)==0,(fmt,mode,line)
   if tag.endswith('PACKET ') or tag=='PACKET ':
    peaks=[max([int(v) for x in l for v in re.findall(r'\b(?:packetbytes|bytes|peak) (\d+)',x)] or [0]) for l in ls]
    assert peaks[1]<=114688,(fmt,mode,peaks)
    print(f'{fmt} {mode} native packet peaks {peaks}')
  got=capture(ds)
  if mode in {'winglate','wingmodel','witchactor','witch-idle','riddlepose'}:
   assert got[1:]==(0,0,0,0,0),(fmt,mode,got)
  total=[x+y for x,y in zip(total,got)]
  print(f'PASS {fmt}: {mode} {got}, native state records exact except render-work counters')
 assert total==[1308,634,57058,15188,55921,3031]
 print(f'PASS {fmt}: route totals {total}; all gameplay state records exact, zero packet rejects')
# The full controller suite includes dynamic views (the eight flying pose
# bins notably), rather than absolute-phase screenshots. Omission changes
# the pace there. Do not equate omission-induced phase shifts with hand
# rendering: compare the two ACTUAL versions independently and require
# the exact verified matching file set, aggregate delta and tight per-view
# bound; the 1308 phase-labelled route tests above independently isolate
# the hand draw call. Keep omitted captures for reproducibility.
names={f.name for f in a.omitted.glob('*.ppm')}
assert len(names)==332 and names<={f.name for f in a.baseline.glob('*.ppm')} and names<={f.name for f in a.capture_root.glob('*.ppm')}
fs=[a.baseline/n for n in sorted(names)]
cnt=[int(np.any(img(f)!=img(a.capture_root/f.name),axis=2).sum()) for f in fs]
assert (len(cnt),sum(v>0 for v in cnt),sum(cnt),max(cnt))==(332,198,9565,146)
print('PASS 332 root views between actual versions, 198 changed/9565 pixels, maximum 146 per view; 134 unchanged. Omitted full-suite timing independently documented, not presumed phase-matched.')
# A frontal human pose must contain obvious pale glove pixels at both hands
# but unchanged face, hair, outfit and background outside localized hand edits.
for side,x0,x1,y0,y1 in [('free',163,184,110,143),('grip',128,151,108,136)]:
 old,new,off=[img(r/'humanexact-exe/humanexact-4.ppm') for r in roots]
 v=np.s_[y0:y1,x0:x1,:]
 m=np.any(new[v]!=off[v],axis=2)
 pale=(new[v].min(2)>150)&(new[v].max(2)-new[v].min(2)<60)&m
 print('native frontal pale hand pixels',side,int(pale.sum()))
 assert pale.sum()>0

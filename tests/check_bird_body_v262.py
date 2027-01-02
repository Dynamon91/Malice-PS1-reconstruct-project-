from pathlib import Path
from PIL import Image
import numpy as np,re,sys
b,c,g,mo,mn,do,dn=map(Path,sys.argv[1:]);src=lambda r:{p.name:p.read_bytes()for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {n for n in a if a[n]!=z[n]}=={'day_birds.h','day_scene.h','calibration.c'};gg=src(g);assert gg['day_birds.h']==z['day_birds.h'] and gg['calibration.c']==a['calibration.c']
# Isolate camera-only difference in day_scene.
s=z['day_scene.h'].decode();i=s.index('/* C747–751 overhead reveal');j=s.index('static int day_bird_head_at(',i);assert (s[:i]+s[j:]).encode()==gg['day_scene.h']
print('PASS geometry and collision byte-identical between final and body-only study; only local camera addition, all texture bytes unchanged')
lines=lambda d,k:[i for i in(d/'trace.log').read_text().splitlines()if i.startswith(k)]
norm=lambda s:re.sub(r' bytes \d+','',s);tim=lambda s:re.sub(r'bird approach move: (239|232) VBlanks','bird approach move: <elapsed> VBlanks',s)
mag=lambda x:(x[:,:,0]>=110)&(x[:,:,1]<=8)&(x[:,:,2]>=110)&(abs(x[:,:,0].astype(int)-x[:,:,2].astype(int))<=8)
for f in ('exe','cue'):
 x=b/'build'/f'birdhead-v261-{f}';y=g/'build'/f'birdhead-v262-{f}';u=mo/'build'/'birdhead-v262-exe';v=mn/'build'/'birdhead-v262-exe'
 a,z=lines(x,'BIRDHEAD '),lines(y,'BIRDHEAD ');assert len(a)==1024 and list(map(norm,a))==list(map(norm,z))
 names=sorted((x/'build').glob('birdhead-*.ppm'));assert len(names)==96;count=pixels=0
 for p in names:
  q=y/'build'/p.name;aa,zz,uu,vv=[np.array(Image.open(j))for j in(p,q,u/'build'/p.name,v/'build'/p.name)]
  di=np.any(aa!=zz,axis=2);ms=(mag(uu)&~mag(aa))|(mag(vv)&~mag(zz));assert not(di&~ms).any(),p.name
  if di.any():count+=1;pixels+=int(di.sum())
  if f=='cue':assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes() and q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
 assert (count,pixels)==(24,362716)
 print(f,'PASS isolated body geometry 96 views, 24 changes/362716 pixels inside creature marker union; 1024 exact physical orbit states')
 x=g/'build'/f'birdeye-v262-{f}';y=c/'build'/f'birdeye-v262-{f}';assert len(lines(x,'BIRDEYE '))==1024 and lines(x,'BIRDEYE ')==lines(y,'BIRDEYE ');assert list(map(norm,lines(x,'BIRDHEAD ')))==list(map(norm,lines(y,'BIRDHEAD ')))
 print(f,'PASS 1024 identical actual camera eye/angle/blocked and physical states, lens/pitch only')
 x=b/'build'/f'full-v261-{f}';y=c/'build'/f'full-v262-{f}';names=sorted((x/'build').glob('*.ppm'));assert len(names)==322
 changes=[p.name for p in names if p.read_bytes()!=(y/'build'/p.name).read_bytes()];assert len(changes)==11
 riddle=[i for i in changes if i.startswith('day-riddle-')];assert len(riddle)==3 and all(i.startswith(('day-bird-','day-cliff-'))for i in changes if i not in riddle)
 k=('PASS ','BIRD ','FLY ','FRONTPHASE','bird approach','bird ','head ','exit ');assert len(lines(x,k))==263 and list(map(tim,lines(x,k)))==list(map(tim,lines(y,k)))
 assert len(lines(y,'PASS '))==242
 print(f,'PASS 322 whole-route captures: 311 exact, eight local changes, three one-VBlank riddle samples; 263 physical/controller rows exact except 239->232 approach VBlanks')
 x=b/'build'/f'riddlesample-v262-{f}';y=c/'build'/f'riddlesample-v262-{f}'
 aa={p.name:p for p in(x/'build').glob('riddlepose-*.ppm')};zz={p.name:p for p in(y/'build').glob('riddlepose-*.ppm')};common=aa.keys()&zz.keys();assert len(aa)==len(zz)==409 and len(common)==148 and all(aa[n].read_bytes()==zz[n].read_bytes() for n in common)
 at={int(s.split()[1]):s for s in lines(x,'RIDDLEPOSE ')};zt={int(s.split()[1]):s for s in lines(y,'RIDDLEPOSE ')};common=at.keys()&zt.keys();assert len(at)==len(zt)==455 and len(common)==158 and all(at[n]==zt[n] for n in common)
 assert lines(x,'RIDDLEEND ')==['RIDDLEEND VBlanks 1020 updates 455 frames 455 peak 55332 overflow 0'] and lines(y,'RIDDLEEND ')==['RIDDLEEND VBlanks 1021 updates 455 frames 455 peak 55124 overflow 0']
 print(f,'PASS separate timed riddle: all 148 shared exact-tick frames and 158 shared states identical, duration one VBlank variance, input lock/455 updates unchanged')
 x=b/'build'/f'birdhead-v261-{f}';y=c/'build'/f'birdhead-v262-{f}';assert list(map(norm,lines(x,'BIRDHEAD ')))==list(map(norm,lines(y,'BIRDHEAD '))) and len(lines(y,'BIRDHEAD '))==1024
 peak=max(int(s.split()[-2])for s in lines(y,'BIRDHEADPEAK '));assert peak==106672 and all(int(s.split()[-1])==0 for s in lines(y,'BIRDHEAD '))
 print(f,'PASS final 1024 orbit states exact, peak106672/114688 zero drops')
 x=b/'build'/f'contactstress-v261-{f}';y=c/'build'/f'contactstress-v262-{f}';k=('PASS ','HEADCEILING','bird ','head ','exit ');assert len(lines(x,k))==112 and list(map(tim,lines(x,k)))==list(map(tim,lines(y,k)))
 print(f,'PASS 112 retail stress records exact except elapsed approach')
 x=b/'build'/f'endurance-v261-{f}';y=c/'build'/f'endurance-v262-{f}';k=('STRESS ','PASS STRESS ');fix=lambda s:re.sub(r' (61180|61182) requested VBlanks',' <elapsed> requested VBlanks',s);assert list(map(fix,lines(x,k)))==list(map(fix,lines(y,k)))
 print(f,'PASS endurance physical trace exact, two VBlank variance, zero errors')
 for tag,d in [('old',do),('new',dn)]:
  p=d/'build'/f'bodyvolume-v262-{f}';s=[i.split() for i in lines(p,'HEADBODY ')];h=[sum(map(int,i[i.index('hit')+1:i.index('hit')+4]))for i in s];body=[sum(map(int,i[i.index('body')+1:i.index('body')+4]))for i in s];assert len(s)==692 and not any(h)
  assert (sum(v>0 for v in body),sum(body))==((386,436700) if tag=='old'else(0,0))
  print(f,'PASS',tag,692,'sampled body-pose states; head hits zero; body intersection poses',sum(v>0 for v in body),'samples',sum(body))
  if tag=='new':assert lines(p,'HEADCEILING ')==lines(c/'build'/f'contactstress-v262-{f}','HEADCEILING ') and len(lines(p,'HEADCEILING '))==3
print('PASS native body geometry, body contact and local camera regression suite')

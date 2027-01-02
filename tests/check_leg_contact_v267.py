from pathlib import Path
import re,sys
b,c,di,old=map(Path,sys.argv[1:])
src=lambda r:{p.name:p.read_bytes()for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {n for n in a if a[n]!=z[n]}=={'day_scene.h'}
lines=lambda r,k:[s for s in (r/'trace.log').read_text().splitlines()if s.startswith(k)]
for f in ('exe','cue'):
 for mode,num,nchanges,npass in [('full',322,44,242),('birdhead',96,95,98)]:
  x=b/'build'/f'{mode}-v266-{f}';y=c/'build'/f'{mode}-v267-{f}'
  names=sorted((x/'build').glob('*.ppm' if mode=='full' else 'birdhead-*.ppm'));assert len(names)==num
  changed={p.name for p in names if p.read_bytes()!=(y/'build'/p.name).read_bytes()};assert len(changed)==nchanges
  if mode=='full':assert all(s.startswith(('day-bird-','day-exit-','day-model-'))for s in changed)
  if f=='cue':
   for p in names:
    assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes()
    q=y/'build'/p.name;assert q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
  aa=lines(x,'PASS ');zz=lines(y,'PASS ');assert len(aa)==len(zz)==npass
  assert [s.replace('lowered head has solid side contact','folded creature has earlier solid leg/side contact')for s in aa]==zz
  assert lines(y,'LEG BLOCK ') and len(lines(y,'LEG WALK '))==13
  assert lines(y,'bird 0 ')==['bird 0 x1639 z5649 y-338 keys4 mask1e lower0']
  assert lines(y,'bird 1 ')==['bird 1 x1947 z5649 y-339 keys5 mask3e lower0']
  assert lines(y,'bird 2 ')==['bird 2 x2255 z5649 y-339 keys6 mask7e lower1']
  assert lines(y,'bird head ')==['bird head x2288 z5583 y-400 lands1']
  assert lines(y,'head middle ')==['head middle x1947 z5583 y-464 lands2']
  assert lines(y,'head high ')==['head high x1628 z5583 y-528 lands3']
  assert lines(y,'exit key ')==['exit key x1628 z6166 y-712 keys7 maskfe entered1']
  if mode=='birdhead':
   oo=lines(y,'BIRDHEAD ');assert len(oo)==1024 and all(int(s.split()[-1])==0 for s in oo)
   assert max(int(s.split()[-2])for s in lines(y,'BIRDHEADPEAK '))==109504
  print(f,'PASS',mode,num,'views',len(changed),'local/route phase changes; all route PASS assertions, three platforms and seven keys')
 x=b/'build'/f'endurance-v266-{f}';y=c/'build'/f'endurance-v267-{f}';k=('STRESS ','PASS STRESS ');assert lines(x,k)==lines(y,k)
 print(f,'PASS identical endurance trace',lines(y,k)[-1])
 y=di/'build'/f'vertex-v267-{f}';s=[i.split()for i in lines(y,'HEADBODY ')];h=[sum(map(int,i[i.index('hit')+1:i.index('hit')+4]))for i in s];vv=[sum(map(int,i[i.index('body')+1:i.index('body')+4]))for i in s]
 assert s and not any(h) and not any(vv)
 assert lines(y,'LEG WALK ')==lines(c/'build'/f'full-v267-{f}','LEG WALK ')
 print(f,'PASS actual diagnostic and retail detour identical,',len(s),'emitted player poses zero head/body envelope hits')
print('PASS native leg-detour route and regression')

from pathlib import Path
import re,sys
b,c,d=map(Path,sys.argv[1:])
src=lambda r:{p.name:p.read_bytes()for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {n for n in a if a[n]!=z[n]}=={'day_birds.h','day_scene.h'}
assert 'day_nest_shape_init();' in z['day_birds.h'].decode() and 'day_bird_nest_support' in z['day_scene.h'].decode()
lines=lambda r,k:[s for s in (r/'trace.log').read_text().splitlines() if s.startswith(k)]
changed_full={'day-bird-key4.ppm','day-bird-key5.ppm','day-bird-key6.ppm','day-bird-standing.ppm','day-cliff-cap2.ppm','day-cliff-cap3.ppm','day-cliff-key.ppm','day-cliff-terrace.ppm'}
def route_normal(s):
 if s.startswith('bird approach move:'):return re.sub(r': \d+ VBlanks', ': <timing> VBlanks',re.sub(r'y-\d+','y<support>',s))
 if s.startswith(('bird approach x','bird 0 ','bird 1 ','bird 2 ')):return re.sub(r'y-\d+','y<support>',s)
 if s.startswith('HEADCEILING '):return re.sub(r'root (\d+) -\d+ (\d+)',r'root \1 <support> \2',s)
 return s
for f in ('exe','cue'):
 for mode,num in [('full',322),('birdhead',96),('contactstress',143)]:
  x=b/'build'/f'{mode}-v264-{f}';y=c/'build'/f'{mode}-v265-{f}'
  names=sorted((x/'build').glob('*.ppm' if mode!='birdhead' else 'birdhead-*.ppm'));assert len(names)==num
  changed={p.name for p in names if p.read_bytes()!=(y/'build'/p.name).read_bytes()}
  if mode=='birdhead':assert len(changed)==24 and all(s.startswith('birdhead-standing-')for s in changed)
  else:assert changed==changed_full
  if f=='cue':
   for p in names:
    assert p.read_bytes()==Path(str(p).replace('-cue','-exe')).read_bytes()
    q=y/'build'/p.name;assert q.read_bytes()==Path(str(q).replace('-cue','-exe')).read_bytes()
  q=[tuple(map(int,m.groups()))for m in re.finditer(r'^NESTSUPPORT root (-?\d+) (-?\d+) (-?\d+) expected (-?\d+) error (-?\d+)',(y/'trace.log').read_text(),re.M)]
  assert len(q)==501 and len(set(q))==93 and min(i[1] for i in q)==-370 and max(abs(i[4])for i in q)==1 and sum(i[3]<-310 for i in q)==413
  k=('PASS ','BIRD ','FLY ','FRONTPHASE','bird approach','bird ','head ','exit ','HEADCEILING')
  aa=lines(x,k);zz=lines(y,k)
  assert len(aa)==len(zz) and list(map(route_normal,aa))==list(map(route_normal,zz))
  if mode=='birdhead':
   aa=lines(x,'BIRDHEAD ');zz=lines(y,'BIRDHEAD ');assert len(aa)==len(zz)==1024
   for i,j in zip(aa,zz):
    if i.startswith('BIRDHEAD standing '):
     assert 'root 1496 -310 5583' in i and 'root 1496 -369 5583' in j
     assert re.sub(r' bytes \d+', ' bytes <render>',i.replace('root 1496 -310 5583','root 1496 -369 5583'))==re.sub(r' bytes \d+', ' bytes <render>',j)
    else:assert i==j
   assert max(int(s.split()[-2])for s in lines(y,'BIRDHEADPEAK '))==106672 and all(int(s.split()[-1])==0 for s in zz)
  print(f,'PASS',mode,num,'views',len(changed),'local changes; 501 measured ground-root states, 93 distinct, max error 1 unit, 413 samples would penetrate mesh at prior fixed root height; route and key/landing state preserved')
 x=b/'build'/f'endurance-v264-{f}';y=c/'build'/f'endurance-v265-{f}';k=('STRESS ','PASS STRESS ');assert lines(x,k)==lines(y,k)
 print(f,'PASS identical endurance trace',lines(y,k)[-1])
 y=d/'build'/f'bodyvolume-v265-{f}';s=[i.split()for i in lines(y,'HEADBODY ')];h=[sum(map(int,i[i.index('hit')+1:i.index('hit')+4]))for i in s];vv=[sum(map(int,i[i.index('body')+1:i.index('body')+4]))for i in s]
 assert len(s)==692 and not any(h) and not any(vv)
 assert len(lines(y,'HEADCEILING '))==3 and lines(y,'HEADCEILING ')==lines(c/'build'/f'contactstress-v265-{f}','HEADCEILING ')
 print(f,'PASS 692 actual emitted player poses zero head and body volume hits, three ceiling attempts')
for f in ('exe','cue'):
 y=c/'build'/f'nestjump2-v265-{f}'
 assert lines(y,'NESTJUMP launch ')==['NESTJUMP launch 1441 -310 5583']
 assert lines(y,'NESTJUMP land ')==['NESTJUMP land 1507 -370 5583 expected -370 lands 28 -> 29']
 assert lines(y,'PASS NESTJUMP ')==['PASS NESTJUMP walk off, jump onto rim, exact local height and no extra key']
 assert not any(int(m.group(1))>int(m.group(2))+2 for m in re.finditer(r'^NESTJUMP air -?\d+ (-?\d+) -?\d+ vy -?\d+ expected (-?\d+)',(y/'trace.log').read_text(),re.M))
 other=c/'build'/'nestjump2-v265-exe'
 assert lines(y,('NESTJUMP ','NESTSUPPORT ','PASS NESTJUMP '))==lines(other,('NESTJUMP ','NESTSUPPORT ','PASS NESTJUMP '))
 print(f,'PASS one actual walk-off, jump onto nest lip, all sampled airborne root heights clear, exact landing 1507 -370 5583, one landing/no key')
print('PASS native shared nest support, retained progression; exact original support and all possible airborne side contacts remain unverified')

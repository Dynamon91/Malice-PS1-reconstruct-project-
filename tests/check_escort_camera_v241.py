from pathlib import Path
import math,re,sys
b,c=map(Path,sys.argv[1:]);src=lambda r:{p.name:p.read_bytes()for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {x for x in a if a[x]!=z[x]}=={'calibration.c'}
p=re.compile(r'NPC\w+ (\w+) (\d+) frame (\d+) root (-?\d+) (-?\d+) (-?\d+) npc (-?\d+) (-?\d+) heading (\d+) hp (\d+) moves (\d+) drop (\d+) eye (-?\d+) (-?\d+) (-?\d+) yaw (\d+) zoom (\d+) blocked (\d+)')
def slab(q,margin):
 x,y,z=q[3:6];ex,ey,ez=q[12:15]
 for side in (-1,1):
  l,h=sorted((side*(260-margin),side*(285+margin)));low,hi=0.,1.
  for u,v,a,b in ((x,ex-x,l,h),(z,ez-z,4340-margin,5050+margin)):
   if v==0:
    if not a<=u<=b:low=2;break
   else:
    t0,t1=sorted(((a-u)/v,(b-u)/v));low=max(low,t0);hi=min(hi,t1)
   if low>hi:break
  if low<=hi:return True
 return False
def panel(q):
 x,y,z=q[3:6];ex,ey,ez=q[12:15];y-=110
 for side in (-1,1):
  for Y in (-215,-370,-525,-680):
   den=side*(ex-x)+(ey-y)*25/155
   if den==0:continue
   t=(260+(Y-y)*25/155-side*x)/den
   if 0<t<1 and 4340<=z+t*(ez-z)<=5050 and Y-155<=y+t*(ey-y)<=Y:return True
 return False
def parse(path):
 assert 'PASS NPC' in path.read_text()
 return [(m[1],*map(int,m.groups()[1:]))for l in path.read_text().splitlines() if (m:=p.fullmatch(l))]
def move(q):
 d=[math.dist(a[12:15],b[12:15])for a,b in zip(q,q[1:]) if b[2]==a[2]+1 and a[3:6]==b[3:6] and a[0]==b[0]=='orbit']
 return max(d,default=0)
lines=lambda d,k:[s for s in(d/'trace.log').read_text().splitlines()if s.startswith(k)]
for f in ('exe','cue'):
 for mode,num in [('escortnpcwall',793),('escortnpcapproach',396),('escortnpcwallclose',793)]:
  old=f'camera{"3" if mode.endswith("close") else ""}-v241-{mode}-{f}'
  x=b/'build'/old;y=c/'build'/f'camera4-v241-{mode}-{f}'
  a,z=parse(x/'trace.log'),parse(y/'trace.log');assert len(a)==len(z)==num
  assert [x[:12]+x[15:17]for x in a]==[x[:12]+x[15:17]for x in z]
  assert not any(slab(v,12)or slab(v,0)or panel(v)for v in z)
  assert all(v[11]==0 for v in z)
  numcross=lambda v:(sum(panel(x)for x in v),sum(slab(x,0)for x in v),sum(slab(x,12)for x in v))
  print(f,'PASS',mode,num,'states; actor, follower, controls identical; panel / wall footprint / 12-unit margin crossings',numcross(a),'->',numcross(z),'max orbit eye step',round(move(a),2),'->',round(move(z),2))
  if mode!='escortnpcapproach':
   assert move(z)<65
   names=sorted((x/'build').glob('*.ppm'));assert len(names)==24
   ch=0
   for v in names:
    n=y/'build'/v.name
    if n.read_bytes()!=v.read_bytes():ch+=1
    if f=='cue':assert v.read_bytes()==Path(str(v).replace('-cue','-exe')).read_bytes() and n.read_bytes()==Path(str(n).replace('-cue','-exe')).read_bytes()
   print(f,'PASS',mode,len(names),'views,',ch,'changed; both formats exact')
 x=b/'build'/f'full-v240-{f}';y=c/'build'/f'camera4-v241-full-{f}';k=('PASS ','FLY ','FRONTPHASE','BIRD ');assert len(lines(x,k))==250 and lines(x,k)==lines(y,k)
 names=sorted((x/'build').glob('*.ppm'));assert len(names)==320;changed=[]
 for v in names:
  n=y/'build'/v.name
  if v.read_bytes()!=n.read_bytes():changed.append(v.name)
  if f=='cue':assert v.read_bytes()==Path(str(v).replace('-cue','-exe')).read_bytes() and n.read_bytes()==Path(str(n).replace('-cue','-exe')).read_bytes()
 print(f,'PASS all 250 native states exact, 320 captures',len(changed),'changed:',changed)
 assert all(n.startswith('escort-') for n in changed)
 x=b/'build'/f'endurance-v240-{f}';y=c/'build'/f'camera4-v241-endurance-{f}';k=('STRESS ','PASS STRESS ');assert len(lines(x,k))==30 and lines(x,k)==lines(y,k);print(f,'PASS identical endurance trace',lines(y,k)[-1])

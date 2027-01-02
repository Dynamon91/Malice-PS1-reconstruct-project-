from pathlib import Path
import re,sys
b,c=map(Path,sys.argv[1:]);src=lambda r:{p.name:p.read_bytes()for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {x for x in a if a[x]!=z[x]}=={'escort_scene.h'}
p=re.compile(r'NPC(?:WALL|APP) (\w+) (\d+) frame (\d+) root (-?\d+) (-?\d+) (-?\d+) npc (-?\d+) (-?\d+) heading (\d+) hp (\d+) moves (\d+) drop (\d+)')
lines=lambda d,k:[s for s in(d/'trace.log').read_text().splitlines()if s.startswith(k)]
for f in ('exe','cue'):
 for mode,num in [('npcwall-v240-probe3',793),('npcapproach2-v240',396)]:
  def rec(r):
   d=r/'build'/f'{mode}-{f}';assert lines(d,'PASS NPC');return [(m[1],*map(int,m.groups()[1:]))for s in(d/'trace.log').read_text().splitlines() if (m:=p.fullmatch(s))]
  a,z=rec(b),rec(c);assert len(a)==len(z)==num
  assert [x[:6]+x[8:10]+x[11:]for x in a]==[x[:6]+x[8:10]+x[11:]for x in z]
  assert all(x[-1]==0 for x in z)
  for u,v in zip(z,z[1:]):
   if v[2]==u[2]+1:assert abs(v[6]-u[6])<=6 and abs(v[7]-u[7])<=6
  def stats(d):
   active=[v for v in d if 4249<=v[7]<=5141];bad=[v for v in active if abs(v[6])+91>260];return len(active),len(bad),max(abs(v[6])+91 for v in active)
  o,n=stats(a),stats(z);assert o[1]>0 and n[1]==0 and n[2]<=253
  if mode.startswith('npcapproach'):assert z[-1][5]<4240 and z[-1][7]<4240 and z[-1][6]==a[-1][6]
  print(f,'PASS',mode,num,'actual states, player exact, no teleport or packet drops, envelope samples / crossings / max extent old',o,'new',n)
 x=b/'build'/f'npcwall-v240-probe3-{f}/build';y=c/'build'/f'npcwall-v240-probe3-{f}/build';names=sorted(x.glob('*.ppm'));assert len(names)==24
 ch=[]
 for v in names:
  n=y/v.name
  if v.read_bytes()!=n.read_bytes():ch.append(v.name)
  if f=='cue':assert v.read_bytes()==Path(str(v).replace('-cue','-exe')).read_bytes() and n.read_bytes()==Path(str(n).replace('-cue','-exe')).read_bytes()
 assert len(ch)==16 and all('center' not in n for n in ch)
 print(f,'PASS 24 orbit captures, 16 edge views changed, centered views exact')
 x=b/'build'/f'full-v239-{f}';y=c/'build'/f'full-v240-{f}';k=('PASS ','FLY ','FRONTPHASE','BIRD ');assert len(lines(x,k))==250 and lines(x,k)==lines(y,k)
 names=sorted((x/'build').glob('*.ppm'));assert len(names)==320
 for v in names:assert v.read_bytes()==(y/'build'/v.name).read_bytes()
 print(f,'PASS all 250 native states and 320 whole-route captures unchanged')
 x=b/'build'/f'endurance-v239-{f}';y=c/'build'/f'endurance-v240-{f}';k=('STRESS ','PASS STRESS ');assert len(lines(x,k))==30 and lines(x,k)==lines(y,k);print(f,'PASS identical endurance trace',lines(y,k)[-1])

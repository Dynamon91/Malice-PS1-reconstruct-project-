from pathlib import Path
import math,re,sys
b,c,bd,cd=map(Path,sys.argv[1:]);src=lambda r:{p.name:p.read_bytes()for p in (r/'src').iterdir()if p.is_file()}
a,z=src(b),src(c);assert a.keys()==z.keys() and {x for x in a if a[x]!=z[x]}=={'day_alice_model.h'}
p=re.compile(r'BODY (\w+) (\d+) frame (\d+) root (-?\d+) (-?\d+) (-?\d+) poseframe (\d+) verts (\d+) xmin (-?\d+) xmax (-?\d+) zmin (-?\d+) zmax (-?\d+) exact (\d+) depth (\d+) footprint (\d+) maxr2 (\d+)')
lines=lambda d,k:[s for s in(d/'trace.log').read_text().splitlines()if s.startswith(k)]
def parse(path):return [(m[1],*map(int,m.groups()[1:]))for s in path.read_text().splitlines() if(m:=p.fullmatch(s))]
for f in ('exe','cue'):
 for mode,num in [('body',963),('combat',434)]:
  x=bd/'build'/f'{mode}-v245-{f}';y=cd/'build'/f'{mode}-v245-{f}'
  ro=b/'build'/f'{"body2-v244" if mode=="body" else "batshot-v245"}-{f}';rn=c/'build'/f'{mode}-v245-{f}';k='NPCWALL '
  assert len(lines(x,k))==num and lines(x,k)==lines(y,k)==lines(ro,k)==lines(rn,k)
  a,z=parse(x/'trace.log'),parse(y/'trace.log');assert len(a)==len(z)==num
  assert all(t[6]==t[2]-1 and t[7]>0 for t in a+z)
  assert all(t[12]==0 and t[13]==0 and t[14]==0 for t in z)
  ch=sum(t!=u for t,u in zip(a,z));old=sum(t[12]>0 for t in a)
  if mode=='body':assert ch==old==0
  else:assert ch==44 and old==40
  print(f,'PASS',mode,num,'actual weapon poses; geometry changes',ch,'wall crossings',old,'-> 0; max penetration',max(t[13]for t in a),'-> 0; diagnostic/retail physical state exact')
  names=sorted((ro/'build').glob('*.ppm'));assert len(names)==24
  nc=0
  for v in names:
   n=rn/'build'/v.name
   if v.read_bytes()!=n.read_bytes():nc+=1
   if f=='cue':assert v.read_bytes()==Path(str(v).replace('-cue','-exe')).read_bytes() and n.read_bytes()==Path(str(n).replace('-cue','-exe')).read_bytes()
  assert nc==(0 if mode=='body' else 8)
  print(f,'PASS',mode,24,'frames;',nc,'changed')
 x=b/'build'/f'batbench-v245-{f}';y=c/'build'/f'batbench-v245-{f}';k=('BATBENCH ','PASS BATBENCH ');assert lines(x,k)==lines(y,k);print(f,'PASS',lines(y,k)[0])
 x=b/'build'/f'full-v244-{f}';y=c/'build'/f'full-v245-{f}';k=('PASS ','FLY ','FRONTPHASE','BIRD ');assert len(lines(x,k))==250 and lines(x,k)==lines(y,k)
 names=sorted((x/'build').glob('*.ppm'));assert len(names)==320
 for v in names:assert v.read_bytes()==(y/'build'/v.name).read_bytes()
 print(f,'PASS all 250 native states and 320 whole-route captures unchanged')
 x=b/'build'/f'endurance-v244-{f}';y=c/'build'/f'endurance-v245-{f}';k=('STRESS ','PASS STRESS ');assert len(lines(x,k))==30 and lines(x,k)==lines(y,k);print(f,'PASS identical endurance trace',lines(y,k)[-1])
